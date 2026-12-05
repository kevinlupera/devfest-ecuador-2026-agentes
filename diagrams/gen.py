import json, sys, os
C = {  # fill, stroke
 'blue':('#a5d8ff','#4a9eed'),'green':('#b2f2bb','#22c55e'),'red':('#ffc9c9','#ef4444'),
 'purple':('#d0bfff','#8b5cf6'),'yellow':('#fff3bf','#f59e0b'),'teal':('#c3fae8','#06b6d4'),
 'orange':('#ffd8a8','#f59e0b'),'pink':('#eebefa','#ec4899')}
TXT={'blue':'#1e3a8a','green':'#14532d','red':'#991b1b','purple':'#4c1d95','yellow':'#78350f','teal':'#134e4a','orange':'#7c2d12','pink':'#831843'}
def box(i,x,y,w,h,t,c,shape='rectangle',fs=20):
    f,s=C[c]; e={'type':shape,'id':i,'x':x,'y':y,'width':w,'height':h,'backgroundColor':f,'fillStyle':'solid','strokeColor':s,'label':{'text':t,'fontSize':fs,'strokeColor':TXT[c]}}
    if shape=='rectangle': e['roundness']={'type':3}
    return e
def zone(i,x,y,w,h,t,c='purple'):
    f,s=C[c]; return [{'type':'rectangle','id':i,'x':x,'y':y,'width':w,'height':h,'backgroundColor':'#f3f0ff','fillStyle':'solid','strokeColor':s,'strokeWidth':1,'strokeStyle':'dashed','roundness':{'type':3}},
      {'type':'text','id':i+'t','x':x+14,'y':y+8,'text':t,'fontSize':18,'strokeColor':'#6d28d9'}]
def arr(i,x,y,pts,label=None,color='#1e1e1e',dash=False,head='arrow',start=None):
    e={'type':'arrow','id':i,'x':x,'y':y,'width':abs(pts[-1][0]),'height':abs(pts[-1][1]),'points':pts,'strokeColor':color,'endArrowhead':head}
    if start: e['startArrowhead']=start
    if dash: e['strokeStyle']='dashed'
    if label: e['label']={'text':label,'fontSize':16}
    return e
def txt(i,x,y,t,fs=18,color='#1e1e1e'): return {'type':'text','id':i,'x':x,'y':y,'text':t,'fontSize':fs,'strokeColor':color}
R='#ef4444'; G='#15803d'; O='#d97706'
D={}
D['agent-loop']=[txt('cap',20,0,'Caso: soporte de un e-commerce · el ciclo se repite hasta cumplir el objetivo',18,'#757575'),
 box('u',20,165,200,110,'Cliente:\n"¿Dónde está\nmi pedido?"','blue',fs=18),
 box('m',330,155,220,130,'Modelo\ndecide el\nsiguiente paso','purple'),arr('a0',220,220,[[0,0],[110,0]]),
 box('t',760,45,260,110,'Herramientas\nconsultar_pedido()\nver_politicas()','orange',fs=18),
 arr('a1',500,155,[[0,0],[0,-55],[260,-55]],'acción: consultar_pedido(4512)'),
 arr('a2',890,155,[[0,0],[0,95],[-340,95]],'observación: "en camino"',color='#0e7490',dash=True),
 box('s',330,390,220,80,'Estado\nlo que ya sabe','teal',fs=18),arr('a3',440,285,[[0,0],[0,105]],'recuerda',color='#0e7490',dash=True),
 box('r',780,350,240,110,'Respuesta:\n"Llega el viernes"','green',fs=18),arr('a4',550,275,[[0,0],[230,130]],color=G),txt('a4L',600,405,'objetivo cumplido',16,G)]
D['multi-agent']=[txt('cap',10,0,'Caso: mesa de ayuda de un e-commerce',18,'#757575'),
 box('u',10,200,150,80,'Reclamo','blue'),box('o',220,180,200,120,'Orquestador\nreparte y une','blue'),arr('a0',160,240,[[0,0],[60,0]]),
 *zone('z',500,20,330,500,'Especialistas'),
 box('p',530,60,270,100,'Agente de pedidos\nAPI de pedidos','purple',fs=18),
 box('q',530,190,270,100,'Agente de políticas\nbase de políticas','purple',fs=18),
 box('w',530,320,270,100,'Redactor\ntono de la marca','purple',fs=18),
 arr('a1',420,205,[[0,0],[110,-95]],start='arrow'),arr('a2',420,240,[[0,0],[110,0]],'traspaso',start='arrow'),arr('a3',420,275,[[0,0],[110,95]],start='arrow'),
 box('r',220,400,200,80,'Respuesta\nal cliente','green'),arr('a4',320,300,[[0,0],[0,100]],'une resultados',color=G),
 txt('n',530,435,'Cada uno: su rol,\nsus herramientas, su contexto',18,'#757575')]
D['antipattern']=[txt('cap',20,0,'Caso: mesa de ayuda de un e-commerce',18,'#757575'),
 box('h',20,130,220,90,'Todo el historial\nva a cada agente','red'),*zone('p',300,40,240,340,'Agentes en paralelo'),
 box('o',330,90,180,80,'Agente de\npedidos','purple'),box('r',330,260,180,80,'Agente de\npolíticas','purple'),
 arr('a1',240,165,[[0,0],[90,-35]],color=R,dash=True),arr('a2',240,185,[[0,0],[90,115]],color=R,dash=True),
 box('s',620,170,190,80,'Campo compartido\n"resultado"','red',fs=18),arr('a3',510,130,[[0,0],[110,70]],'misma clave'),arr('a4',510,300,[[0,0],[110,-70]]),
 box('w',600,330,230,80,'El último pisa al\nprimero, sin error','yellow'),arr('a5',715,250,[[0,0],[0,80]])]
D['one-key']=[*zone('p',20,20,230,340,'Agentes en paralelo'),box('o',45,70,180,80,'Agente de\npedidos','purple'),box('r',45,240,180,80,'Agente de\npolíticas','purple'),
 box('k1',340,70,210,80,'hallazgos_pedido','green',fs=18),box('k2',340,240,210,80,'hallazgos_politica','green',fs=18),
 arr('a1',225,110,[[0,0],[115,0]],'escribe'),arr('a2',225,280,[[0,0],[115,0]],'escribe'),
 box('m',640,150,180,90,'Unión\nexplícita','blue'),arr('a3',550,110,[[0,0],[90,60]]),arr('a4',550,280,[[0,0],[90,-60]]),
 box('w',900,150,170,90,'Respuesta\nal cliente','blue'),arr('a5',820,195,[[0,0],[80,0]]),
 box('e',340,410,210,80,'Registro de eventos\n(solo se agrega)','teal',fs=18),arr('a6',445,320,[[0,0],[0,90]],'cada escritura = un evento',color='#0e7490',dash=True),
 txt('n',640,425,'Si algo falla, podés\nreproducir y auditar',18,'#757575')]
D['saga']=[txt('cap',20,0,'Caso: reembolso en un e-commerce',18,'#757575'),
 box('a',20,40,240,90,'1. Reservar reembolso\n(pasarela de pagos)','green',fs=18),box('b',330,40,240,90,'2. Crear ticket\n(CRM)','green'),
 box('c',640,40,240,90,'3. Avisar al cliente\nFALLA el email','red',fs=18),arr('x1',260,85,[[0,0],[70,0]]),arr('x2',570,85,[[0,0],[70,0]]),
 txt('k',20,145,'Cada paso usa la clave: ID de ejecución + paso',16,G),
 box('cb',330,240,240,90,'Compensar 2:\ncerrar ticket','orange'),box('ca',20,240,240,90,'Compensar 1:\nanular la reserva','orange'),
 arr('y1',760,130,[[0,0],[0,155],[-190,155]],'deshacer',color=O,dash=True),arr('y2',330,285,[[0,0],[-70,0]],color=O,dash=True),
 box('hu',20,420,240,80,'Escalar a una persona','yellow',fs=18),arr('y3',140,330,[[0,0],[0,90]],'si no se puede deshacer',color=O,dash=True),
 txt('n',330,440,'Orden inverso: se deshace el negocio,\nno los bytes',18,'#757575')]
L='#b0b0b0'
D['checkpoint']=[txt('cap',30,-30,'Caso: apertura de cuenta en un banco (validación de identidad)',18,'#757575'),
 box('r',30,20,160,60,'Orquestador','blue',fs=18),box('ag',350,20,160,60,'Agentes','purple'),box('st',660,20,220,60,'Registro durable\n(base de datos)','teal',fs=16),
 arr('l1',110,80,[[0,0],[0,470]],color=L,dash=True,head=None),arr('l2',430,80,[[0,0],[0,470]],color=L,dash=True,head=None),arr('l3',770,80,[[0,0],[0,470]],color=L,dash=True,head=None),
 arr('m1',110,130,[[0,0],[320,0]],'llega la solicitud'),arr('m2',430,180,[[0,0],[340,0]],'guardado: identidad validada',color=G),
 arr('m3',430,230,[[0,0],[340,0]],'guardado: consulta al buró (pagada)',color=G),
 box('cr',60,270,760,50,'El proceso se cae (despliegue, error, tiempo agotado)','red',fs=18),
 arr('m4',110,370,[[0,0],[660,0]],'reanudar con el ID de ejecución'),
 arr('m5',770,430,[[0,0],[-660,0]],'pasos ya completados',dash=True),
 arr('m6',110,500,[[0,0],[320,0]],'sigue en Aprobar: no paga el buró otra vez',color=G)]
D['handoff']=[box('u',10,140,130,70,'Reclamo','blue'),box('c',200,125,200,100,'Clasificador\nmodelo chico','blue'),
 arr('a1',140,175,[[0,0],[60,0]]),box('i',560,125,200,100,'Investigadores','purple'),
 arr('a2',400,175,[[0,0],[160,0]],'traspaso tipado',color=G),
 txt('sch',395,230,'categoría · prioridad · resumen',16,G),
 box('h',380,20,200,60,'historial completo','red',fs=18),txt('no',590,35,'NO viaja',20,R),
 box('w',860,125,180,100,'Redactor\nmodelo grande','blue'),arr('a3',760,175,[[0,0],[100,0]]),
 box('old',560,330,200,80,'Eventos viejos','teal'),box('cp',860,330,180,80,'Compactación\n(resumen)','purple',fs=18),
 arr('a4',760,370,[[0,0],[100,0]]),arr('a5',950,330,[[0,0],[0,-105]])]
D['budget']=[box('a',20,190,150,80,'Agente de\nsoporte','purple',fs=18),box('d',240,130,280,200,'¿Se pasa del\npresupuesto\ndel ticket?','yellow','diamond',18),
 arr('a1',170,230,[[0,0],[70,0]]),box('l',620,40,200,80,'Llamada\nal modelo','green'),
 box('x',620,330,200,90,'Cortar y escalar\na una persona','red',fs=18),
 arr('a2',450,180,[[0,0],[170,-100]],'no',color=G),arr('a3',450,280,[[0,0],[170,95]],'sí',color=R),
 box('t',890,40,170,80,'Sumar tokens\nal consumo','teal',fs=18),arr('a4',820,80,[[0,0],[70,0]]),
 arr('a5',975,40,[[0,0],[0,-30],[-880,-30],[-880,150]],'siguiente llamada',dash=True,color='#757575'),
 txt('cap',20,420,'Caso: tope de USD 0,05 por ticket de soporte',18,'#757575')]
D['otel']=[box('wf',330,20,320,70,'invoke_workflow complaints','purple',fs=18),
 box('c',20,170,280,80,'invoke_agent\nclassifier','blue'),box('i',350,170,280,80,'invoke_agent\ninvestigator','blue'),box('w',680,170,280,80,'invoke_agent\nwriter','blue'),
 arr('a1',490,90,[[0,0],[-330,80]]),arr('a2',490,90,[[0,0],[0,80]]),arr('a3',490,90,[[0,0],[330,80]]),
 box('l1',20,330,280,90,'call_llm\ngen_ai.usage.*','green',fs=18),box('t',350,330,280,90,'execute_tool\nget_orders','orange',fs=18),box('l3',680,330,280,90,'call_llm\ngen_ai.usage.*','green',fs=18),
 arr('b1',160,250,[[0,0],[0,80]]),arr('b2',490,250,[[0,0],[0,80]]),arr('b3',820,250,[[0,0],[0,80]]),
 txt('n',20,450,'Todos llevan gen_ai.conversation.id  ->  exporta por OTLP a Jaeger o Cloud Trace',18,'#757575')]
D['run-id']=[box('r',380,200,220,120,'ID de\nejecución','yellow','ellipse',24),
 box('st',40,40,200,80,'Estado','purple'),box('ev',40,400,200,80,'Registro\nde eventos','teal',fs=18),box('sp',740,40,200,80,'Trazas\nen Phoenix','blue',fs=18),box('j',740,400,200,80,'Ticket\nen el CRM','pink',fs=18),
 arr('a1',240,100,[[0,0],[160,120]],head=None),arr('a2',240,420,[[0,0],[160,-120]],head=None),arr('a3',740,100,[[0,0],[-160,120]],head=None),arr('a4',740,420,[[0,0],[-160,-120]],head=None)]
D['architecture']=[*zone('o',200,10,800,280,'Orquestador'),box('in',10,110,150,70,'Reclamo','blue'),
 box('cl',225,100,160,80,'Clasificador','blue'),*zone('pa',420,50,200,220,'En paralelo'),
 box('ia',440,90,160,70,'Ag. pedidos','purple',fs=18),box('ib',440,180,160,70,'Ag. políticas','purple',fs=18),
 box('wr',660,100,140,80,'Redactor','blue'),box('rv',835,100,140,80,'Revisor','blue'),
 box('be',1060,90,200,100,'Backend\n(pagos, CRM)\nfuente de verdad','green',fs=16),
 arr('a0',160,145,[[0,0],[65,-5]]),arr('a1',385,140,[[0,0],[55,0]]),arr('a2',620,140,[[0,0],[40,0]]),arr('a3',800,140,[[0,0],[35,0]]),
 arr('a4',975,140,[[0,0],[85,0]],'confirma',color=G),
 box('ev',200,390,250,90,'Registro de eventos\nSQLite → Postgres','teal',fs=18),box('tb',480,390,250,90,'Presupuesto de tokens\npor agente y ejecución','yellow',fs=16),box('otl',760,390,240,90,'Trazas\n→ Phoenix','pink',fs=18),
 arr('d1',325,290,[[0,0],[0,100]],'1 clave por agente'),arr('d2',605,290,[[0,0],[0,100]],'traspaso tipado'),arr('d3',880,290,[[0,0],[0,100]],'tokens + ID'),
 arr('rid',325,480,[[0,0],[0,50],[555,50],[555,0]],'el ID de ejecución une todo',dash=True,color='#757575')]
def unlabel(v):
    out=[]
    for e in v:
        out.append(e)
        if e['type']=='arrow' and 'label' in e:
            t=e.pop('label')['text']; pts=e['points']
            segs=list(zip(pts,pts[1:])); (a,b)=max(segs,key=lambda q:abs(q[1][0]-q[0][0])+abs(q[1][1]-q[0][1]))
            mx=e['x']+(a[0]+b[0])/2; my=e['y']+(a[1]+b[1])/2; w=len(t)*16*0.5
            col=e.get('strokeColor','#1e1e1e'); col='#1e1e1e' if col in('#1e1e1e',) else col
            if abs(b[0]-a[0])>=abs(b[1]-a[1]): out.append(txt(e['id']+'L',mx-w/2,my-28,t,16,col))
            else: out.append(txt(e['id']+'L',mx+10,my-10,t,16,col))
    return out
D={k:unlabel(v) for k,v in D.items()}
for k,v in D.items(): json.dump(v,open(f'{k}.json','w'),ensure_ascii=False)
print(list(D))
