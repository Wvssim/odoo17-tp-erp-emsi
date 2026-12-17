P=env['tp.projet']
r=P.create({'name':'Projet CRUD','responsable':'Wassim'}); assert r.statut=='brouillon'
r.statut='en_cours'; assert P.search([('name','=','Projet CRUD')]).statut=='en_cours'
r.unlink(); assert not P.search([('name','=','Projet CRUD')])
P.create({'name':'Ancien projet LAB5','description':'x'}); env.cr.commit(); print('LAB5 CRUD OK')
