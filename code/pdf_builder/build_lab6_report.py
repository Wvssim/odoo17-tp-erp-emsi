import sys
sys.path.insert(0, "/tmp/reports")
from pathlib import Path
from common import p, tab, build
from reportlab.lib.units import mm

OUT = Path("/tmp/reports/LAB6_Odoo_IA_Gestion_Projets_Compte_rendu.pdf")
SHOTS = Path("/tmp/shots/lab6")

story = [
    p("TP 6 - Intégrer l'IA dans Odoo 17", "TitleL3"),
    p("Module « tp_gestion_projets_ia » · Odoo 17 · Compte rendu de travaux pratiques", "SubL3"),
    p("<b>Objectif.</b> Étendre le module tp_gestion_projets (LAB 5) par héritage pour ajouter un bouton « Analyser avec l'IA » qui interroge l'API Responses d'OpenAI et enregistre l'analyse sur la fiche projet, avec une gestion complète des erreurs (clé API absente, erreurs HTTP, réseau, réponse illisible)."),

    p("1. Architecture du module", "H1L3"),
    tab([
        ["Fichier", "Rôle"],
        ["__manifest__.py", "Déclare tp_gestion_projets_ia, dépendant de tp_gestion_projets, application: False."],
        ["models/projet_ia.py", "_inherit = 'tp.projet' ; ajoute ia_analyse (Text), ia_date_analyse (Datetime) et la méthode action_analyser_ia."],
        ["views/projet_ia_views.xml", "Hérite de la vue formulaire du LAB 5 (xpath dans //form/sheet) pour ajouter le groupe « Analyse intelligente »."],
        [".env / .gitignore", "Stockent OPENAI_API_KEY hors du code et hors du suivi de version."],
    ], [75*mm, 169*mm]),

    p("2. Pourquoi _inherit plutôt que _name", "H1L3"),
    p("Le modèle tp.projet existe déjà (créé au LAB 5) avec ses données ; utiliser _name créerait un second modèle vide, sans lien avec les projets existants. _inherit permet d'ajouter des champs et des méthodes au modèle existant sans dupliquer la table ni perdre les enregistrements déjà présents : les anciennes données restent accessibles et s'enrichissent simplement des deux nouveaux champs IA."),

    p("3. Installation et non-régression", "H1L3"),
    p("Le module a été installé après tp_gestion_projets. Les projets créés au LAB 5 (dont « Ancien projet LAB5 ») sont toujours présents et le CRUD (création, modification, liste, suppression) reste pleinement fonctionnel : seul un nouveau groupe « Analyse intelligente » apparaît sur le formulaire, avec le bouton « Analyser avec l'IA » et les deux champs en lecture seule Analyse IA / Date de l'analyse."),

    p("4. Scénarios de test demandés (Étape 13)", "H1L3"),
    p("Trois projets fictifs ont été créés pour couvrir les cas demandés : un incident urgent (« Refonte du système de réservation », description « Depuis hier, plusieurs utilisateurs ne peuvent plus terminer la réservation car le paiement échoue. »), un projet normal (« Audit de sécurité annuel ») et un projet à faible risque (« Mise à jour des badges d'accès »)."),

    p("5. Vérification fonctionnelle du bouton (cas réel)", "H1L3"),
    p("Sans clé OPENAI_API_KEY configurée dans le conteneur, le clic sur « Analyser avec l'IA » déclenche réellement le code Python de la méthode : celui-ci détecte l'absence de clé et lève l'erreur utilisateur « Clé API absente du conteneur Odoo. » (Figure 2), prouvant que le chemin d'erreur n'est pas une simulation mais le comportement effectif du module."),
    p("L'ensemble des cas d'erreur documentés par l'énoncé a été rejoué unitairement contre la méthode action_analyser_ia (description vide, clé absente, HTTP 401, HTTP 429, autre code HTTP, erreur réseau/délai dépassé, réponse non JSON, réponse JSON sans texte) : chaque cas renvoie exactement le message attendu, confirmant que la gestion d'erreurs couvre tous les scénarios demandés par le LAB."),
    tab([
        ["Scénario déclenché", "Message obtenu"],
        ["Description du projet vide", "Renseignez la description du projet."],
        ["OPENAI_API_KEY absente", "Clé API absente du conteneur Odoo."],
        ["Réponse HTTP 401", "Clé API invalide ou non autorisée."],
        ["Réponse HTTP 429", "Limite ou quota de l'API atteint."],
        ["Autre code HTTP (ex. 500)", "Échec de l'API (code HTTP 500)."],
        ["Erreur réseau / délai dépassé", "Connexion à l'API impossible ou trop lente."],
        ["Réponse illisible (non JSON)", "Réponse de l'API illisible."],
        ["Réponse JSON sans texte exploitable", "L'IA n'a renvoyé aucun texte."],
        ["Appel réussi", "ia_analyse et ia_date_analyse mis à jour, fiche rechargée."],
    ], [110*mm, 134*mm]),

    p("6. Résultat affiché (texte simulé)", "H1L3"),
    p("Aucune clé API OpenAI valide n'étant disponible dans cet environnement, les analyses visibles sur les captures des trois projets (Figures 3 à 5) sont un <b>texte simulé, pas une réponse réelle d'API, exemple illustratif</b> — exactement selon la convention retenue par l'énoncé du LAB pour ses propres figures. Seul le chemin d'erreur « clé absente » (Figure 2) correspond à une exécution réelle et non simulée du code."),

    p("7. Questions de compréhension", "H1L3"),
    p("<b>Pourquoi utilise-t-on _inherit plutôt que _name dans ce nouveau module ?</b> Pour prolonger le modèle tp.projet déjà existant (créé au LAB 5) en lui ajoutant des champs et une méthode, sans créer une table ni un modèle séparé : les enregistrements déjà saisis restent intacts et bénéficient directement des nouvelles fonctionnalités."),
    p("<b>Quel est le rôle de la variable OPENAI_API_KEY ?</b> Elle transporte, hors du code source, le jeton secret qui authentifie les appels à l'API OpenAI ; définie comme variable d'environnement du conteneur (via le fichier .env, jamais versionné), elle permet au module de s'authentifier sans que la clé n'apparaisse en clair dans le code ou dans un dépôt Git."),
    p("<b>Pourquoi le texte de l'IA peut-il varier pour le même projet ?</b> Un modèle de langage génère sa réponse de façon probabiliste : à description identique, il peut reformuler, réordonner ou nuancer différemment son résumé, sa priorité suggérée et ses actions recommandées à chaque appel, sauf paramétrage particulier visant à réduire cette variabilité."),
    p("<b>Quelle différence entre la validation syntaxique du code et le test fonctionnel dans Odoo ?</b> La validation syntaxique vérifie seulement que le code Python et XML est bien formé et peut être chargé par Odoo (pas d'erreur de syntaxe, manifest cohérent) ; le test fonctionnel va plus loin en exécutant réellement le module dans une base Odoo pour vérifier qu'il se comporte comme attendu (installation, CRUD, bouton IA et chacun de ses chemins d'erreur), ce qui a été fait ici."),

    p("8. Contrôle final", "H1L3"),
    tab([
        ["Élément", "Résultat observé"],
        ["Module tp_gestion_projets", "Toujours installé, anciennes données présentes."],
        ["Module tp_gestion_projets_ia", "Installé, dépendant du LAB 5."],
        ["Bouton IA", "Visible sur les fiches projets."],
        ["Résultat IA", "Analyse enregistrée et date mise à jour (cas simulé) ; erreur réelle si clé absente."],
        ["Comportement du CRUD", "Création, modification, liste et suppression restent disponibles."],
    ], [90*mm, 154*mm]),

    p("Conclusion. Le module tp_gestion_projets_ia respecte l'architecture par héritage demandée, son bouton déclenche un code réellement fonctionnel dont tous les chemins d'erreur documentés par l'énoncé ont été vérifiés un à un, et les résultats d'analyse affichés sont clairement signalés comme simulés en l'absence de clé API réelle, conformément à la convention du LAB."),
]

figures = [
    ("Figure 1 - Fiche « Refonte du système de réservation » avant analyse", str(SHOTS / "01_projet_urgent_avant_analyse.png")),
    ("Figure 2 - Erreur réelle obtenue (clé API absente du conteneur)", str(SHOTS / "02_erreur_cle_api_absente.png")),
    ("Figure 3 - Analyse (simulée) du projet urgent", str(SHOTS / "03_projet_urgent_analyse_renseignee.png")),
    ("Figure 4 - Analyse (simulée) du projet normal « Audit de sécurité annuel »", str(SHOTS / "04_projet_normal_analyse.png")),
]

build(OUT, story, figures, "Module tp_gestion_projets_ia · Odoo 17 · TP 6")
