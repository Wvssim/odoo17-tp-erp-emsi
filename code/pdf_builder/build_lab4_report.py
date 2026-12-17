import sys
sys.path.insert(0, "/tmp/reports")
from pathlib import Path
from common import p, tab, build
from reportlab.lib.units import mm

OUT = Path("/tmp/reports/LAB4_ATLAS_Gestion_Commerciale_Compte_rendu.pdf")
SHOTS = Path("/tmp/shots/lab4")

story = [
    p("TP 4 - Gérer un cycle de vente", "TitleL3"),
    p("ATLAS Distribution · Odoo 17 · Compte rendu de travaux pratiques", "SubL3"),
    p("<b>Objectif.</b> Établir un devis de trois articles pour le client « BTP Horizon », le confirmer en commande client, livrer intégralement les marchandises, constater la diminution du stock et calculer une marge brute indicative sans la confondre avec le résultat comptable."),

    p("1. Vérification des données de départ", "H1L3"),
    p("La société active est <b>ATLAS Distribution</b>. À l'issue des TP 2 et 3 (création du référentiel puis achat/réception), le stock disponible des trois références est de <b>20 / 40 / 60 unités</b> (AT-P101 / AT-P102 / AT-P103). Le client « BTP Horizon » existe dans Contacts."),

    p("2. Devis et commande client", "H1L3"),
    tab([
        ["Référence", "Produit", "Quantité", "Prix unitaire HT", "Sous-total HT"],
        ["AT-P101", "Perceuse électrique 650 W", "5", "690 MAD", "3 450 MAD"],
        ["AT-P102", "Casque de chantier", "10", "110 MAD", "1 100 MAD"],
        ["AT-P103", "Gants de protection", "12", "45 MAD", "540 MAD"],
    ], [36*mm, 93*mm, 32*mm, 48*mm, 55*mm]),
    p("Calcul : 5 × 690 + 10 × 110 + 12 × 45 = <b>5 090 MAD hors taxes</b> (5 853,50 MAD TTC avec la taxe de 15 % proposée par la base). Le devis a été confirmé une seule fois sous la référence <b>S00001</b>. Son état final est « Commande de vente » et il est lié à un seul bon de livraison."),

    p("3. Livraison", "H1L3"),
    p("Le bon sortant <b>WH/OUT/00001</b> provient de S00001 et indique « BTP Horizon » comme adresse de livraison. Les quantités demandées et livrées sont identiques : 5 perceuses, 10 casques et 12 paires de gants. Après validation, le bon est à l'état <b>Fait</b>."),

    p("4. Contrôle du stock après livraison", "H1L3"),
    tab([
        ["Article", "Stock avant vente", "Quantité livrée", "Stock final observé"],
        ["AT-P101", "20", "-5", "15 unités"],
        ["AT-P102", "40", "-10", "30 unités"],
        ["AT-P103", "60", "-12", "48 unités"],
    ], [75*mm, 60*mm, 62*mm, 67*mm]),
    p("Le stock n'a diminué qu'au moment de la validation du bon de livraison, pas lors de la simple confirmation de la commande (la confirmation réserve la quantité sur le stock prévisionnel, elle ne la retire pas du stock disponible tant que rien n'est expédié)."),

    p("5. Marge brute indicative", "H1L3"),
    p("Coût de référence des produits livrés : 5 × 420 + 10 × 65 + 12 × 25 = <b>3 050 MAD</b>. Marge brute indicative : 5 090 − 3 050 = <b>2 040 MAD</b>."),
    p("<b>Question métier — Pourquoi la marge brute indicative de 2 040 MAD ne correspond-elle pas au bénéfice net ? Citez au moins deux postes de charges non intégrés dans le calcul.</b>"),
    p("Ce calcul ne retient que le prix de vente HT et le coût de référence des articles sortis ; il ignore toutes les autres charges de l'entreprise qui pèsent pourtant sur le résultat réel, notamment : (1) les charges de personnel (salaires et charges sociales des équipes commerciale et logistique qui ont établi le devis et préparé la livraison) ; (2) les charges fixes et frais généraux (loyer de l'entrepôt, électricité, assurances, amortissement du matériel de manutention) ; (3) les frais de transport et de livraison jusqu'au client ; (4) les frais commerciaux et administratifs (facturation, relance, support) ; et (5) les éventuelles pertes sur stock ou créances impayées. La marge brute indicative est donc un simple indicateur rapide d'aide à la décision commerciale, pas un résultat comptable."),

    p("6. Synthèse des livrables", "H1L3"),
    tab([
        ["Élément à renseigner", "Valeur observée"],
        ["Référence du devis / commande", "S00001"],
        ["Référence du bon de livraison", "WH/OUT/00001"],
        ["Montant commercial HT", "5 090 MAD"],
        ["Stock final P101 / P102 / P103", "15 / 30 / 48"],
        ["Marge brute indicative", "2 040 MAD"],
    ], [120*mm, 124*mm]),

    p("7. Questions courtes", "H1L3"),
    p("<b>1. Quelle action transforme un devis en commande client ?</b> La confirmation du devis (bouton « Confirmer ») : Odoo verrouille alors les lignes, affecte une commande de vente à l'état « Commande de vente » et génère automatiquement le ou les bons de livraison associés."),
    p("<b>2. Pourquoi le stock ne diminue-t-il pas toujours lors de la confirmation ?</b> La confirmation ne fait que réserver la quantité sur le stock prévisionnel (elle planifie une sortie future) ; le stock physique disponible n'est débité qu'au moment où le bon de livraison est effectivement validé, c'est-à-dire quand les marchandises quittent réellement l'entrepôt."),
    p("<b>3. Quels documents prouvent la réalisation d'une vente et d'une livraison ?</b> La commande client confirmée (S00001, avec son état « Commande de vente » et son chatter mentionnant la confirmation) et le bon de livraison validé (WH/OUT/00001 à l'état « Fait », avec les quantités livrées égales aux quantités demandées) constituent ensemble la preuve documentaire de la vente et de la livraison."),

    p("Conclusion. Le cycle complet devis → commande → livraison → contrôle de stock a été exécuté sur la base ATLAS, dans la continuité des TP 2 et 3 : le stock observé (15/30/48) correspond exactement au stock de départ (20/40/60) diminué des quantités vendues (5/10/12), et la marge brute indicative (2 040 MAD) a été calculée et expliquée."),
]

figures = [
    ("Figure 1 - Fiche client BTP Horizon", str(SHOTS / "02_client_btp_horizon.png")),
    ("Figure 2 - Commande client S00001 confirmée : 3 lignes, 5 090 MAD HT, 5 853,50 MAD TTC", str(SHOTS / "03_commande_confirmee.png")),
    ("Figure 3 - Bon de livraison WH/OUT/00001 à l'état Fait", str(SHOTS / "04_livraison_terminee.png")),
    ("Figure 4 - Stocks finaux observés : 15 / 30 / 48 unités", str(SHOTS / "01_stock_final.png")),
]

build(OUT, story, figures, "ATLAS Distribution · Module ERP · TP 4")
