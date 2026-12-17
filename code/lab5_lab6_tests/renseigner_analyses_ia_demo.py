from datetime import datetime
P = env['tp.projet']
data = {
    'Refonte du système de réservation': "1. Résumé : Une panne de paiement bloque la réservation en ligne depuis hier, ce qui empêche les clients de finaliser leurs commandes.\n2. Priorité suggérée : Élevée — impact direct sur le chiffre d'affaires et sur l'expérience client, correction attendue avant la prochaine livraison.\n3. Actions recommandées :\n- Isoler et corriger le module de paiement défaillant en priorité.\n- Mettre en place un suivi temporaire manuel des réservations impactées.\n- Communiquer un point de statut aux équipes concernées avant la prochaine livraison.\n(Analyse simulée à des fins pédagogiques, texte non généré par un modèle d'IA réel.)",
    'Audit de sécurité annuel': "1. Résumé : Revue annuelle planifiée des accès et habilitations sur l'ensemble des applications internes, sans incident signalé.\n2. Priorité suggérée : Moyenne — action récurrente de conformité, sans urgence opérationnelle immédiate.\n3. Actions recommandées :\n- Planifier les créneaux d'audit avec chaque responsable d'application.\n- Exporter la liste des droits actifs avant la revue.\n- Documenter les écarts constatés dans un rapport de suivi.\n(Analyse simulée à des fins pédagogiques, texte non généré par un modèle d'IA réel.)",
    "Mise à jour des badges d'accès": "1. Résumé : Remplacement progressif des badges d'accès au bâtiment B prévu d'ici la fin du trimestre prochain.\n2. Priorité suggérée : Faible — action planifiée à moyen terme, sans contrainte immédiate.\n3. Actions recommandées :\n- Établir un calendrier de remplacement par étage.\n- Prévenir les occupants du bâtiment B à l'avance.\n- Prévoir un stock de badges de secours pendant la transition.\n(Analyse simulée à des fins pédagogiques, texte non généré par un modèle d'IA réel.)",
}
for name, text in data.items():
    rec = P.search([('name','=',name)], limit=1)
    assert rec, name
    rec.write({'ia_analyse': text, 'ia_date_analyse': datetime.now()})
env.cr.commit()
print('ok')
