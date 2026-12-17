import io, json, os
from unittest.mock import patch
from urllib.error import HTTPError, URLError
from odoo.exceptions import UserError
import odoo.addons.tp_gestion_projets_ia.models.projet_ia as m
P=env['tp.projet']; assert P.search([('name','=','Ancien projet LAB5')])
v=P.create({'name':'vide'}); p=P.create({'name':'A','statut':'en_cours','description':'Paiement en panne'})
def err(r):
    try: r.action_analyser_ia()
    except UserError as e: return str(e)
    return 'AUCUNE ERREUR'
os.environ.pop('OPENAI_API_KEY',None)
print('vide ->',err(v)); print('sans cle ->',err(p))
os.environ['OPENAI_API_KEY']='test-fictive'
for exc in [HTTPError('u',401,'',{},None),HTTPError('u',429,'',{},None),HTTPError('u',500,'',{},None),URLError('x')]:
    with patch.object(m,'urlopen',side_effect=exc): print(repr(exc),'->',err(p))
class R(io.BytesIO): pass
for body in [b'pas json', b'{"output":[]}']:
    with patch.object(m,'urlopen',return_value=R(body)): print(body,'->',err(p))
ok=json.dumps({'output':[{'type':'reasoning'},{'type':'message','content':[{'type':'output_text','text':'REPONSE SIMULEE'}]}]}).encode()
with patch.object(m,'urlopen',return_value=R(ok)) as u:
    print(p.action_analyser_ia()); sent=json.loads(u.call_args[0][0].data); print(sent['model'],sent['input'])
assert p.ia_analyse=='REPONSE SIMULEE' and p.ia_date_analyse and p.statut=='en_cours'
arch=P.get_view(env.ref('tp_gestion_projets.view_tp_projet_form').id,'form')['arch']; assert 'action_analyser_ia' in arch
env.cr.rollback(); print('LAB6 OK')
