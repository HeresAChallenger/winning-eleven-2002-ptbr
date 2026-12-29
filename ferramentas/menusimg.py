# rótulos-imagem dos menus (DATSEL, DATSEL2, EDTR_2D)
from tools.pinta import *
import os,struct
from folhas import Arq
_F=[n for n in('DATSEL','DATSEL2','DATSEL3','EDTR_2D','EDT_2D')]
def em_todos(arq,P,u,v,m,arqs=_F,ref='DATSEL'):
    h,w=m.shape;r=_O(ref).le(P,u,v,w,h);k=0
    for n in arqs:
        try:
            if not (_O(n).le(P,u,v,w,h)==r).all():continue
        except KeyError:continue
        arq('BIN/%s.BIN'%n).poe(P,u,v,m);k+=1
    assert k,(P,u,v)
_c={}
def _O(n):return _c.setdefault(n,Arq('BIN/%s.BIN'%n))
def menus(arq):
    t=lambda P,u,v,w,h,m:em_todos(arq,P,u,v,m)
    P=(384,256)
    for u,v,w,s in((128,128,48,'Aleatório'),(176,128,48,'Reiniciar'),(128,152,32,'OK'),(168,152,40,'Voltar')):
        em_todos(arq,P,u,v,caixa(lut(alfa(s,13,18,24,w-(6 if s=='Reiniciar' else 2)),(0,0,2,5,8,8)),w,24,'d' if s=='Reiniciar' else 'e'))
    P=(448,256)
    fino=lambda s,w:caixa(lut(alfa(s,10,12,16,w-4,.62,FINA,1.6),(0,0,8,8)),w,16)
    for v,s in((64,'Confirmar'),(80,'Cancelar'),(96,'Apagar'),(112,'Ajuda')):em_todos(arq,P,16,v,fino(s,88))
    q=lambda s,w:caixa(lut(alfa(s,10,12,16,w-1,.62),(0,0,8,8)),w,16)
    em_todos(arq,P,0,128,q('Controle',40));em_todos(arq,P,8,144,q('CPU',48));em_todos(arq,P,0,160,q('Manual',40));em_todos(arq,P,40,160,q('Semi',40))
    P=(448,0)
    st=lambda s,w,al='d':caixa(lut(alfa(s,9,12,16,w-1,.62),(0,0,0xc,0xb,9,9)),w,16,al)
    for u,v,w,s in((128,160,48,'ATAQUE'),(136,176,40,'DEFESA'),(136,192,40,'FORÇA'),(136,208,32,'VELOC.'),(128,224,56,'TÉCNICA')):em_todos(arq,P,u,v,st(s,w,'c'))
    em_todos(arq,P,176,160,caixa(sombra(alfa('Padrão',12,13,16,46)),48,16));em_todos(arq,P,144,240,caixa(sombra(alfa('Aleatório',12,13,16,70)),80,16,'e'))
    se=lambda s,w,al='e':caixa(lut(alfa(s,15.5,18,24,w-1,.6,SERIF,1.3),(0,1,3,5,7,8,0xa,0xb,0xc,0xd,0xf)),w,24,al)
    em_todos(arq,P,24,160,se('Partida',64));em_todos(arq,P,72,208,se('Olimpíadas',56));em_todos(arq,P,0,232,se('Copa',32));em_todos(arq,P,32,232,se('Liga',48));em_todos(arq,P,80,232,se('Mestre',48))
    # CASA / FORA no lugar de HOME / AWAY e a caixa sem TEAM
    for v,s in((128,'CASA'),(144,'FORA')):em_todos(arq,P,128,v,np.where((m:=caixa(lut(alfa(s,14,15,16,32,.6),(0,3,6,0xa,0xc,0xf,0xf)),32,16))==0,5,m).astype(np.uint8))
    b=_O('DATSEL').le(P,176,176,80,24);b[4:19,40:75]=5;b[0:4,40:75]=b[0:4,10:11];em_todos(arq,P,176,176,b)
def grupos_menus(d,base):
    def ent(a,**k):
        i=a-base;e=list(struct.unpack_from('<BBBBhhBB',d,i))
        for c,v in k.items():e['w h u v x y f c'.split().index(c)]=v
        struct.pack_into('<BBBBhhBB',d,i,*e)
    nada=dict(w=1,h=1,u=112,v=130)
    ent(0x800f7bd8,w=64,h=24,u=24,v=160,x=119);ent(0x800f7be2,**nada)
    ent(0x800f7da6,**nada);ent(0x800f7d9c,x=-160)
    ent(0x800f7c28,u=32,v=232);ent(0x800f7c32,**nada);ent(0x800f7c46,x=-118);ent(0x800f855a,**nada)
    n=0
    for i in range(0,len(d)-9,2):
        if d[i]==32 and d[i+1]==16 and d[i+2]==128 and d[i+3] in(128,144) and d[i+9] in(101,249) and d[i+8] in(0,255):
            x=struct.unpack_from('<h',d,i+4)[0]
            if abs(x)<320:struct.pack_into('<h',d,i+4,x+22);n+=1
    print('casa/fora',n)
def grupos_ingles(arq):
    for v,s in((224,'CASA'),(240,'FORA')):em_todos(arq,(896,256),224,v,caixa(lut(alfa(s,11,13,16,29,.75,SANS,1.2),(0,0,0xe,0xb,9)),32,16),arqs=['DATSEL','DATSEL3','EDTR_2D'])
    P=(448,256);n=lambda s,w:lut(alfa(s,11,13,16,w-2,.62,SANS,1.2),(0,0xe,4,2))
    em_todos(arq,P,128,160,caixa(n('Times',40),40,16,'e'));em_todos(arq,P,168,160,caixa(n('Grupo',46),46,16,'e'))
    em_todos(arq,P,128,208,caixa(n('Divisão',60),60,16,'e'));em_todos(arq,P,128,224,caixa(lut(alfa('Divisão',11,13,16,56,.62,SANS,1.2),(0,0xc,8,5)),58,16,'e'))
