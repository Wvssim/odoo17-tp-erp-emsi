# TP / TD Odoo 17 — Module ERP (EMSI Casablanca)

Travaux pratiques du module **ERP sous Odoo 17** (Pr. Mohammed AIT DAOUD) :
cycle de vente ATLAS Distribution, création d'un module Odoo CRUD, puis
intégration d'une analyse IA. Ce dépôt réunit les sujets, les comptes rendus
PDF et tout le code exécuté/testé.

## Contenu du dépôt

```
rapports-pdf/   Sujets des LAB (xxx_sujet.pdf) + comptes rendus rédigés (xxx_Compte_rendu.pdf)
code/
  tp_gestion_projets/       Module Odoo du LAB 5 (modèle tp.projet, vues, sécurité)
  tp_gestion_projets_ia/    Module Odoo du LAB 6 (hérite de tp.projet, bouton IA)
  lab4_scenario/            Script XML-RPC du cycle de vente ATLAS (LAB 4)
  lab5_lab6_tests/          Scripts de vérification (CRUD LAB 5, scénarios d'erreur IA LAB 6)
  pdf_builder/              Scripts ReportLab ayant généré les comptes rendus PDF
screenshots/    Captures d'écran réelles (Odoo 17, instance de test) par LAB
```

## LAB 4 — Gérer un cycle de vente (ATLAS Distribution)

Devis de 3 lignes pour le client **BTP Horizon**, confirmation en commande
client, livraison complète, puis contrôle du stock et calcul d'une marge
brute indicative.

| Élément | Valeur |
|---|---|
| Commande client | S00001 — 5 090 MAD HT |
| Bon de livraison | WH/OUT/00001 — Fait |
| Stock final (P101/P102/P103) | 15 / 30 / 48 |
| Marge brute indicative | 2 040 MAD |

<p>
<img src="screenshots/lab4/03_commande_confirmee.png" width="420"/>
<img src="screenshots/lab4/04_livraison_terminee.png" width="420"/>
</p>
<img src="screenshots/lab4/01_stock_final.png" width="420"/>

Détails complets, calculs et réponses aux questions : `rapports-pdf/LAB4_ATLAS_Gestion_Commerciale_Compte_rendu.pdf`.

## LAB 5 — Créer un module Odoo CRUD

Module `tp_gestion_projets` : modèle `tp.projet` (nom, responsable, date de
début, statut, description), menu dédié, vues liste/formulaire, sécurité.
Les quatre opérations CRUD ont été testées sur une instance réelle.

<p>
<img src="screenshots/lab5/01_liste_projets.png" width="420"/>
<img src="screenshots/lab5/02_formulaire_projet.png" width="420"/>
</p>
<img src="screenshots/lab5/05_liste_apres_suppression.png" width="420"/>

Détails complets : `rapports-pdf/LAB5_Module_Odoo_CRUD_Compte_rendu.pdf`.

## LAB 6 — Intégrer l'IA dans Odoo 17

Module `tp_gestion_projets_ia` (`_inherit` de `tp.projet`) : bouton
« Analyser avec l'IA » appelant l'API Responses d'OpenAI, avec gestion
complète des erreurs (clé API absente, HTTP 401/429/autre, réseau, réponse
illisible). Le cas « clé API absente » a été déclenché réellement (pas une
simulation) ; les textes d'analyse affichés sont explicitement signalés
comme simulés en l'absence de clé API valide.

<p>
<img src="screenshots/lab6/02_erreur_cle_api_absente.png" width="420"/>
<img src="screenshots/lab6/03_projet_urgent_analyse_renseignee.png" width="420"/>
</p>

Détails complets, tableau des erreurs vérifiées et réponses aux questions
de compréhension : `rapports-pdf/LAB6_Odoo_IA_Gestion_Projets_Compte_rendu.pdf`.

## Remarques

- Le code des modules (`tp_gestion_projets`, `tp_gestion_projets_ia`) est
  conforme aux énoncés et a été installé et testé sur une instance Odoo 17.
- Les scripts de `lab4_scenario/` et `lab5_lab6_tests/` sont les scripts
  réellement exécutés pour produire les résultats ci-dessus (XML-RPC pour
  le LAB 4, ORM/odoo-shell pour les vérifications CRUD et IA du LAB 5/6).
- `pdf_builder/` contient les scripts ReportLab utilisés pour générer les
  comptes rendus PDF à partir des résultats et des captures d'écran.
