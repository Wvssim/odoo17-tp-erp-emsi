import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from odoo import fields, models, _
from odoo.exceptions import UserError


class TpProjetIA(models.Model):
    _inherit = "tp.projet"

    ia_analyse = fields.Text(string="Analyse IA", readonly=True)
    ia_date_analyse = fields.Datetime(
        string="Date de l'analyse", readonly=True
    )

    def action_analyser_ia(self):
        self.ensure_one()
        if not self.description or not self.description.strip():
            raise UserError(_("Renseignez la description du projet."))

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise UserError(_("Clé API absente du conteneur Odoo."))

        prompt = (
            "Nom du projet : " + (self.name or "") + "\n"
            + "Statut : " + (self.statut or "") + "\n"
            + "Description : " + self.description[:2500]
        )
        payload = {
            "model": "gpt-5.4-mini",
            "instructions": (
                "Tu assistes une équipe de gestion de projets. "
                "Réponds en français en 3 rubriques : "
                "1. Résumé (2 phrases), "
                "2. Priorité suggérée (faible, moyenne ou élevée) "
                "avec justification, "
                "3. Trois actions recommandées. "
                "N'invente aucun fait absent du projet. "
                "Il s'agit d'une suggestion, pas d'une décision."
            ),
            "input": prompt,
            "max_output_tokens": 500,
            "store": False,
        }
        request = Request(
            "https://api.openai.com/v1/responses",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": "Bearer " + api_key,
                "Content-Type": "application/json",
            },
            method="POST",
        )

        try:
            with urlopen(request, timeout=35) as response:
                result = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            if exc.code == 401:
                raise UserError(_("Clé API invalide ou non autorisée.")) from exc
            if exc.code == 429:
                raise UserError(_("Limite ou quota de l'API atteint.")) from exc
            raise UserError(
                _("Échec de l'API (code HTTP %s).") % exc.code
            ) from exc
        except (URLError, TimeoutError, OSError) as exc:
            raise UserError(
                _("Connexion à l'API impossible ou trop lente.")
            ) from exc
        except (ValueError, UnicodeError) as exc:
            raise UserError(_("Réponse de l'API illisible.")) from exc

        textes = [
            bloc.get("text", "")
            for element in result.get("output", [])
            if element.get("type") == "message"
            for bloc in element.get("content", [])
            if bloc.get("type") == "output_text"
        ]
        analyse = "\n".join(textes).strip()
        if not analyse:
            raise UserError(_("L'IA n'a renvoyé aucun texte."))

        self.write({
            "ia_analyse": analyse,
            "ia_date_analyse": fields.Datetime.now(),
        })
        return {"type": "ir.actions.client", "tag": "reload"}
