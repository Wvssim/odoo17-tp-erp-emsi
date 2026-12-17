import xmlrpc.client as x
U='http://localhost:8070';D='atlas_td';u=x.ServerProxy(U+'/xmlrpc/2/common').authenticate(D,'admin','admin',{})
m=x.ServerProxy(U+'/xmlrpc/2/object',allow_none=True)
c=lambda mo,me,*a,**k:m.execute_kw(D,u,'admin',mo,me,list(a),k)
S=[('AT-P101',5),('AT-P102',10),('AT-P103',12)]
def st():return [(p['default_code'],p['qty_available'],p['virtual_available']) for p in c('product.product','search_read',[['default_code','like','AT-P']],fields=['default_code','qty_available','virtual_available'],order='default_code')]
print('avant',st())
b=c('res.partner','search',[['name','=','BTP Horizon']]);assert len(b)==1
ids=[c('product.product','search',[['default_code','=',k]])[0] for k,_ in S]
o=c('sale.order','create',{'partner_id':b[0],'order_line':[[0,0,{'product_id':i,'product_uom_qty':q}] for i,(_,q) in zip(ids,S)]})
f=['name','state','amount_untaxed','amount_total','margin','picking_ids']
f=[k for k in f if k in c('sale.order','fields_get',[],attributes=['string'])]
print(c('sale.order','read',[o],fields=f)); c('sale.order','action_confirm',[o])
r=c('sale.order','read',[o],fields=f)[0];print(r,st())
p=r['picking_ids'];print(c('stock.picking','read',p,fields=['name','state'])); print(c('stock.picking','button_validate',p))
print(c('stock.picking','read',p,fields=['name','state','backorder_ids']),st(),c('sale.order.line','search_read',[['order_id','=',o]],fields=['qty_delivered','price_unit']))
