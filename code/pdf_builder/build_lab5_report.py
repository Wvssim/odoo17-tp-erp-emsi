import sys
sys.path.insert(0, "/tmp/reports")
from pathlib import Path
from common import p, tab, build
from reportlab.lib.units import mm

OUT = Path("/tmp/reports/LAB5_Module_Odoo_CRUD_Compte_rendu.pdf")
SHOTS = Path("/tmp/shots/lab5")

story = [
    p("TP 5 - Créer un module Odoo CRUD", "TitleL3"),
    p("Module « tp_gestion_projets » · Odoo 17 · Compte rendu de travaux pratiques", "SubL3"),
    p("<b>Objectif.</b> Développer de A à Z un module Odoo personnalisé « tp_gestion_projets » définissant un nouveau modèle « tp.projet », ses vues liste et formulaire, son menu dédié et ses droits d'accès, puis vérifier en conditions réelles les quatre opérations CRUD (créer, lire, modifier, supprimer)."),

    p("1. Architecture du module", "H1L3"),
    tab([
        ["Fichier", "Rôle"],
        ["__manifest__.py", "Déclare le module (nom, version, dépendance à base, données chargées, application: True)."],
        ["__init__.py / models/__init__.py", "Importent le sous-dossier models pour exposer le modèle Python à Odoo."],
        ["models/projet.py", "Modèle tp.projet : champs name, responsable, date_debut, statut (sélection brouillon/en_cours/termine), description."],
        ["security/ir.model.access.csv", "Droit d'accès CRUD du modèle pour le groupe base.group_user."],
        ["views/projet_views.xml", "Action fenêtre, menu racine « Projets TP » + sous-menu « Gestion des Projets », vue liste et vue formulaire."],
    ], [75*mm, 169*mm]),

    p("2. Installation", "H1L3"),
    p("Le module a été placé dans le dossier addons monté par le conteneur Odoo, la liste des modules a été mise à jour (mode développeur), puis « tp_gestion_projets » a été recherché et installé. L'installation s'est terminée sans erreur : le menu « Projets TP » apparaît dans la barre d'applications, avec son sous-menu « Gestion des Projets »."),

    p("3. Vérification du CRUD", "H1L3"),
    p("<b>Create.</b> Plusieurs fiches projets ont été créées (ex. « Portail commandes clients », responsable « Équipe développement », statut « En cours », avec sa description), en plus d'un ancien projet déjà présent dans la base. La vue liste affiche désormais l'ensemble des enregistrements avec leurs quatre colonnes (Nom du projet, Responsable, Date de début, Statut)."),
    p("<b>Read.</b> L'ouverture d'une fiche depuis la liste affiche correctement tous les champs du formulaire : nom, responsable, date de début, statut et description."),
    p("<b>Update.</b> Le statut de la fiche « Portail commandes clients » a été changé de « En cours » à « Terminé » puis enregistré ; la vue liste reflète immédiatement la nouvelle valeur après retour à la liste."),
    p("<b>Delete.</b> La fiche a été sélectionnée puis supprimée via le menu Actions → Delete ; la liste repasse de 5 à 4 enregistrements, confirmant la suppression effective en base."),

    p("4. Contrôle final", "H1L3"),
    tab([
        ["Élément", "Résultat observé"],
        ["Module tp_gestion_projets", "Installé sans erreur, menu « Projets TP » visible."],
        ["Vue liste", "Affiche les 4 colonnes attendues et se met à jour après chaque opération."],
        ["Vue formulaire", "Affiche tous les champs du modèle, modifiables et enregistrables."],
        ["Sécurité (ir.model.access.csv)", "L'utilisateur admin peut créer, lire, modifier et supprimer sans erreur de droits."],
        ["CRUD complet", "Create, Read, Update et Delete vérifiés avec succès sur des données réelles."],
    ], [90*mm, 154*mm]),

    p("Conclusion. Le module tp_gestion_projets reproduit fidèlement la structure demandée (manifest, modèle, sécurité, vues) et les quatre opérations CRUD ont été exécutées et vérifiées sur l'instance Odoo, sans contournement ni simulation : les captures ci-après montrent l'état réel de la base avant et après chaque opération."),
]

figures = [
    ("Figure 1 - Vue liste « Projets TP » après création des fiches", str(SHOTS / "01_liste_projets.png")),
    ("Figure 2 - Fiche formulaire « Portail commandes clients » (lecture)", str(SHOTS / "02_formulaire_projet.png")),
    ("Figure 3 - Fiche après modification du statut en « Terminé »", str(SHOTS / "03_apres_modification_statut.png")),
    ("Figure 4 - Vue liste mise à jour après la modification", str(SHOTS / "04_liste_mise_a_jour.png")),
    ("Figure 5 - Vue liste après suppression de la fiche (5 → 4 enregistrements)", str(SHOTS / "05_liste_apres_suppression.png")),
]

build(OUT, story, figures, "Module tp_gestion_projets · Odoo 17 · TP 5")
