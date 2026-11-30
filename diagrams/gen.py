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
def arr(i,x,y,pts,label=None,color='#1e1e1e',dash=False,head='arrow'):
    e={'type':'arrow','id':i,'x':x,'y':y,'width':abs(pts[-1][0]),'height':abs(pts[-1][1]),'points':pts,'strokeColor':color,'endArrowhead':head}
    if dash: e['strokeStyle']='dashed'
    if label: e['label']={'text':label,'fontSize':16}
    return e
def txt(i,x,y,t,fs=18,color='#1e1e1e'): return {'type':'text','id':i,'x':x,'y':y,'text':t,'fontSize':fs,'strokeColor':color}
R='#ef4444'; G='#15803d'; O='#d97706'
D={}
D['antipattern']=[box('h',20,130,220,90,'Historial completo\n(crece sin control)','red'),*zone('p',300,40,240,340,'ParallelAgent'),
 box('o',330,90,180,80,'Investigador\npedidos','purple'),box('r',330,260,180,80,'Investigador\npolíticas','purple'),
 arr('a1',240,165,[[0,0],[90,-35]],color=R,dash=True),arr('a2',240,185,[[0,0],[90,115]],color=R,dash=True),
 box('s',620,170,190,80,'state.findings','red'),arr('a3',510,130,[[0,0],[110,70]],'misma clave'),arr('a4',510,300,[[0,0],[110,-70]]),
 box('w',610,330,210,80,'Gana el último\nevento agregado','yellow'),arr('a5',715,250,[[0,0],[0,80]])]
D['one-key']=[*zone('p',20,20,230,340,'ParallelAgent'),box('o',45,70,180,80,'Investigador\npedidos','purple'),box('r',45,240,180,80,'Investigador\npolíticas','purple'),
 box('k1',340,70,210,80,'findings_orders','green'),box('k2',340,240,210,80,'findings_policy','green'),
 arr('a1',225,110,[[0,0],[115,0]],'state_delta'),arr('a2',225,280,[[0,0],[115,0]],'state_delta'),
 box('m',640,150,180,90,'Merge\nexplícito','blue'),arr('a3',550,110,[[0,0],[90,60]]),arr('a4',550,280,[[0,0],[90,-60]]),
 box('w',900,150,150,90,'Redactor','blue'),arr('a5',820,195,[[0,0],[80,0]]),
 box('e',340,410,210,80,'Event log\nappend-only','teal'),arr('a6',445,320,[[0,0],[0,90]],'cada escritura = evento',color='#0e7490',dash=True)]
D['saga']=[box('a',20,40,240,90,'1. Reservar reembolso\nkey: run_id:1','green'),box('b',330,40,240,90,'2. Crear ticket\nkey: run_id:2','green'),
 box('c',640,40,240,90,'3. Enviar email\nFALLA','red'),arr('x1',260,85,[[0,0],[70,0]]),arr('x2',570,85,[[0,0],[70,0]]),
 box('cb',330,240,240,90,'Compensar 2:\ncerrar ticket','orange'),box('ca',20,240,240,90,'Compensar 1:\nliberar reembolso','orange'),
 arr('y1',760,130,[[0,0],[0,155],[-190,155]],'deshacer',color=O,dash=True),arr('y2',330,285,[[0,0],[-70,0]],color=O,dash=True),
 box('hu',20,420,240,80,'Escalar a humano','yellow'),arr('y3',140,330,[[0,0],[0,90]],'si no se puede deshacer',color=O,dash=True),
 txt('n',330,440,'Orden inverso: undo de negocio,\nno rollback de bytes',18,'#757575')]
L='#b0b0b0'
D['checkpoint']=[box('r',30,20,160,60,'Runner','blue'),box('ag',350,20,160,60,'Agentes','purple'),box('st',660,20,220,60,'Session store\n(SQLite)','teal',fs=18),
 arr('l1',110,80,[[0,0],[0,470]],color=L,dash=True,head=None),arr('l2',430,80,[[0,0],[0,470]],color=L,dash=True,head=None),arr('l3',770,80,[[0,0],[0,470]],color=L,dash=True,head=None),
 arr('m1',110,130,[[0,0],[320,0]],'run_async(new_message)'),arr('m2',430,180,[[0,0],[340,0]],'checkpoint: Clasificador',color=G),
 arr('m3',430,230,[[0,0],[340,0]],'checkpoint: Investigadores',color=G),
 box('cr',60,270,760,50,'Ctrl+C: el proceso muere','red',fs=18),
 arr('m4',110,370,[[0,0],[660,0]],'run_async(invocation_id) sin new_message'),
 arr('m5',770,430,[[0,0],[-660,0]],'eventos + checkpoints',dash=True),
 arr('m6',110,500,[[0,0],[320,0]],'reanuda en Redactor',color=G)]
D['handoff']=[box('u',10,140,130,70,'Reclamo','blue'),box('c',200,125,200,100,'Clasificador\nmodelo chico','blue'),
 arr('a1',140,175,[[0,0],[60,0]]),box('i',560,125,200,100,'Investigadores','purple'),
 arr('a2',400,175,[[0,0],[160,0]],'handoff tipado',color=G),
 txt('sch',395,230,'category · priority · summary',16,G),
 box('h',380,20,200,60,'historial completo','red',fs=18),txt('no',590,35,'NO viaja',20,R),
 box('w',860,125,180,100,'Redactor\nmodelo grande','blue'),arr('a3',760,175,[[0,0],[100,0]]),
 box('old',560,330,200,80,'Eventos viejos','teal'),box('cp',860,330,180,80,'Compactación\n(resumen LLM)','purple',fs=18),
 arr('a4',760,370,[[0,0],[100,0]]),arr('a5',950,330,[[0,0],[0,-105]])]
D['budget']=[box('a',20,190,150,80,'Agente','purple'),box('d',240,130,280,200,'before_model\ncallback\ntokens > budget?','yellow','diamond',18),
 arr('a1',170,230,[[0,0],[70,0]]),box('l',620,40,200,80,'Llamada al LLM','green'),
 box('x',620,330,200,90,'LlmResponse:\ncorta el run','red'),
 arr('a2',450,180,[[0,0],[170,-100]],'no',color=G),arr('a3',450,280,[[0,0],[170,95]],'sí',color=R),
 box('t',890,40,170,80,'Suma tokens\nal estado','teal',fs=18),arr('a4',820,80,[[0,0],[70,0]]),
 arr('a5',975,40,[[0,0],[0,-30],[-880,-30],[-880,150]],'siguiente llamada',dash=True,color='#757575')]
D['otel']=[box('wf',330,20,320,70,'invoke_workflow complaints','purple',fs=18),
 box('c',20,170,280,80,'invoke_agent\nclassifier','blue'),box('i',350,170,280,80,'invoke_agent\ninvestigator','blue'),box('w',680,170,280,80,'invoke_agent\nwriter','blue'),
 arr('a1',490,90,[[0,0],[-330,80]]),arr('a2',490,90,[[0,0],[0,80]]),arr('a3',490,90,[[0,0],[330,80]]),
 box('l1',20,330,280,90,'call_llm\ngen_ai.usage.*','green',fs=18),box('t',350,330,280,90,'execute_tool\nget_orders','orange',fs=18),box('l3',680,330,280,90,'call_llm\ngen_ai.usage.*','green',fs=18),
 arr('b1',160,250,[[0,0],[0,80]]),arr('b2',490,250,[[0,0],[0,80]]),arr('b3',820,250,[[0,0],[0,80]]),
 txt('n',20,450,'Todos llevan gen_ai.conversation.id  ->  exporta por OTLP a Jaeger o Cloud Trace',18,'#757575')]
D['run-id']=[box('r',380,200,220,120,'run_id','yellow','ellipse',26),
 box('st',40,40,200,80,'Estado','purple'),box('ev',40,400,200,80,'Event log','teal'),box('sp',740,40,200,80,'Spans OTel','blue'),box('j',740,400,200,80,'Jaeger','pink'),
 arr('a1',240,100,[[0,0],[160,120]],head=None),arr('a2',240,420,[[0,0],[160,-120]],head=None),arr('a3',740,100,[[0,0],[-160,120]],head=None),arr('a4',740,420,[[0,0],[-160,-120]],head=None)]
D['architecture']=[*zone('o',200,10,800,280,'Orchestrator (SequentialAgent)'),box('in',10,110,150,70,'Reclamo','blue'),
 box('cl',225,100,160,80,'Clasificador','blue'),*zone('pa',420,50,200,220,'ParallelAgent'),
 box('ia',440,90,160,70,'Inv. pedidos','purple',fs=18),box('ib',440,180,160,70,'Inv. políticas','purple',fs=18),
 box('wr',660,100,140,80,'Redactor','blue'),box('rv',835,100,140,80,'Revisor','blue'),
 arr('a0',160,145,[[0,0],[65,-5]]),arr('a1',385,140,[[0,0],[55,0]]),arr('a2',620,140,[[0,0],[40,0]]),arr('a3',800,140,[[0,0],[35,0]]),
 box('ev',200,390,250,90,'Event log append-only\nSQLite -> Postgres','teal',fs=18),box('tb',480,390,250,90,'Presupuesto de tokens\n+ routing LiteLLM','yellow',fs=18),box('otl',760,390,240,90,'Spans OTel\n-> Jaeger / OTLP','pink',fs=18),
 arr('d1',325,290,[[0,0],[0,100]],'1 clave/agente'),arr('d2',605,290,[[0,0],[0,100]],'handoff tipado'),arr('d3',880,290,[[0,0],[0,100]],'spans GenAI'),
 arr('rid',325,480,[[0,0],[0,50],[555,50],[555,0]],'run_id correlaciona todo',dash=True,color='#757575')]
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
