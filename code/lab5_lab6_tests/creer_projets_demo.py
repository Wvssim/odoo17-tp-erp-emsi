P = env['tp.projet']
P.search([('name','in',['Portail commandes clients','Refonte du système de réservation','Audit de sécurité annuel','Mise à jour des badges d\'accès'])]).unlink()

p1 = P.create({
    'name': "Portail commandes clients",
    'responsable': "Équipe développement",
    'date_debut': '2026-12-17',
    'statut': 'en_cours',
    'description': "Mise en place du suivi des commandes en ligne pour les clients professionnels.",
})
p_urgent = P.create({
    'name': "Refonte du système de réservation",
    'responsable': "Équipe développement",
    'date_debut': '2026-12-17',
    'statut': 'en_cours',
    'description': "Depuis hier, plusieurs utilisateurs ne peuvent plus terminer la réservation car le paiement échoue. Le projet doit être corrigé avant la prochaine livraison.",
})
p_normal = P.create({
    'name': "Audit de sécurité annuel",
    'responsable': "Équipe sécurité",
    'date_debut': '2026-12-20',
    'statut': 'brouillon',
    'description': "Revue annuelle planifiée des accès et des habilitations sur l'ensemble des applications internes, sans incident en cours.",
})
p_faible = P.create({
    'name': "Mise à jour des badges d'accès",
    'responsable': "Service généraux",
    'date_debut': '2027-02-01',
    'statut': 'brouillon',
    'description': "Remplacement progressif des badges d'accès au bâtiment B d'ici la fin du trimestre prochain, sans urgence particulière.",
})
env.cr.commit()
print('created', p1.id, p_urgent.id, p_normal.id, p_faible.id)
