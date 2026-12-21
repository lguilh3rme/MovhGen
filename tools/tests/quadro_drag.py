"""Quadro: arrastar exercício/bloco, mover entre dias, Ctrl+Z.
Uso: python3 tools/tests/quadro_drag.py $PWD/index.html"""
import sys
from playwright.sync_api import sync_playwright

STUB = """window.__resp=function(){return {data:null,error:null}};
window.supabase={createClient:function(){function mk(t){const st={t:t,op:'select'};const q=new Proxy(function(){},{get(_,k){
 if(k==='then'){return function(res,rej){Promise.resolve(window.__resp(st)).then(res,rej)}}
 return function(){var a=[].slice.call(arguments);if(['insert','update','delete','upsert'].indexOf(k)>=0)st.op=k;(st[k]=st[k]||[]).push(a);return q}},apply(){return q}});return q}
return {from:mk,rpc:function(){return Promise.resolve({data:null,error:null})},auth:{getSession:function(){return Promise.resolve({data:{session:null}})},signOut:function(){return Promise.resolve()},onAuthStateChange:function(){return {data:{subscription:{unsubscribe(){}}}}},signInWithPassword:function(){return Promise.resolve({data:null,error:null})}},storage:{from:function(){return {}}},channel:function(){return {on(){return this},subscribe(){return this}}}}}};"""
R = []
def ck(n, c): R.append((n, bool(c))); print(('OK   ' if c else 'FAIL ') + n)

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1400, 'height': 900})
    pg.set_default_timeout(15000)
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/*supabase-js*', lambda r: r.fulfill(body=STUB, content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
    pg.goto('file://' + sys.argv[1]); pg.wait_for_timeout(1200)
    pg.evaluate("()=>{window.confirm=()=>true;_selSplit=DEFAULT_SPLITS[0];loadSplit();}")
    sid = pg.evaluate("semanas[0].id")
    pg.evaluate("nav('kb-'+semanas[0].id)"); pg.wait_for_timeout(500)
    # garante exercícios: bloco principal do dia 1 com 3 itens, e do dia 2 com 1
    pg.evaluate("""()=>{const d0=semanas[0].dias[0],d1=semanas[0].dias[1];
      const bi=d0.blocos.findIndex(b=>b.exercicios);d0.blocos[bi].exercicios=[{nome:'AAA',series:'3',reps:'10'},{nome:'BBB',series:'3',reps:'10'},{nome:'CCC',series:'3',reps:'10'}];
      const bj=d1.blocos.findIndex(b=>b.exercicios);d1.blocos[bj].exercicios=[{nome:'ZZZ',series:'3',reps:'10'}];renderKanbanSemana(semanas[0].id);}""")
    pg.wait_for_timeout(300)
    nomes = lambda d: pg.evaluate("(d)=>{const x=semanas[0].dias[d].blocos.find(b=>b.exercicios&&b.exercicios.length);return x.exercicios.map(e=>e.nome).join(',')}", d)
    ck('base AAA,BBB,CCC', nomes(0) == 'AAA,BBB,CCC')
    # 1) arrasto real: AAA para depois de CCC (metade de baixo)
    cards = pg.locator('#page-kb-%s .kb-col >> nth=0' % sid).locator('.kb-card')
    a = cards.nth(0); c = cards.nth(2)
    cb = c.bounding_box()
    a.drag_to(c, target_position={'x': cb['width']/2, 'y': cb['height']-3}); pg.wait_for_timeout(400)
    ck('AAA vai para depois de CCC (%s)' % nomes(0), nomes(0) == 'BBB,CCC,AAA')
    ck('sem marcas de arrasto sobrando', pg.evaluate("document.querySelectorAll('.kb-dragging,.kb-ins-top,.kb-ins-bot,.kb-drop-ok').length") == 0)
    # 2) desfazer
    pg.keyboard.press('Control+z'); pg.wait_for_timeout(400)
    ck('Ctrl+Z desfaz (%s)' % nomes(0), nomes(0) == 'AAA,BBB,CCC')
    # 3) exercício para outro dia (função de drop)
    pg.evaluate("()=>{const d0=semanas[0].dias[0].id,d1=semanas[0].dias[1].id;const bi=fDia(d0).blocos.findIndex(b=>b.exercicios&&b.exercicios.length),bj=fDia(d1).blocos.findIndex(b=>b.exercicios&&b.exercicios.length);kbMoverEx(d0,bi,0,d1,bj,0);}")
    ck('AAA foi para o dia 2 (%s | %s)' % (nomes(0), nomes(1)), nomes(0) == 'BBB,CCC' and nomes(1) == 'AAA,ZZZ')
    pg.evaluate("kbDesfazer()")
    ck('desfazer devolve os dois dias', nomes(0) == 'AAA,BBB,CCC' and nomes(1) == 'ZZZ')
    # 4) bloco inteiro para outro dia
    n0 = pg.evaluate("semanas[0].dias[0].blocos.length"); n1 = pg.evaluate("semanas[0].dias[1].blocos.length")
    pg.evaluate("()=>{kbMoverBloco(semanas[0].dias[0].id,0,semanas[0].dias[1].id,1)}")
    ck('bloco mudou de dia', pg.evaluate("semanas[0].dias[0].blocos.length") == n0 - 1 and pg.evaluate("semanas[0].dias[1].blocos.length") == n1 + 1)
    pg.evaluate("kbDesfazer()")
    ck('desfazer bloco', pg.evaluate("semanas[0].dias[0].blocos.length") == n0 and pg.evaluate("semanas[0].dias[1].blocos.length") == n1)
    # 5) soltar no mesmo lugar não cria histórico
    u = pg.evaluate("_kbUndo.length"); pg.evaluate("()=>{kbMoverBloco(semanas[0].dias[0].id,1,semanas[0].dias[0].id,1)}")
    ck('mesmo lugar não registra', pg.evaluate("_kbUndo.length") == u)
    # 6) Análise técnica: correções automáticas
    pg.evaluate("""()=>{const sem=semanas[0];sem.dias.forEach(d=>d.blocos.forEach(b=>{if(b.id==='pri'){b.obs='';b.exercicios=[{nome:'Agachamento Livre',series:'3',reps:'8',rest:"90s"},{nome:'Cadeira Extensora',series:'3',reps:'12',rest:"3'"}]}}));}""")
    al = pg.evaluate("kbAnaliseDados(semanas[0]).alertas.filter(a=>a.fix).map(a=>a.fix).join(',')")
    ck('alertas trazem ação (%s)' % al, 'rest' in al and 'regra' in al)
    pg.evaluate("kbFix('rest',semanas[0].id)")
    rs = pg.evaluate("(()=>{const o=[];semanas[0].dias.forEach(d=>d.blocos.forEach(b=>{if(b.id==='pri')b.exercicios.forEach(e=>o.push(e.nome+':'+e.rest))}));return o.slice(0,2).join('|')})()")
    ck('descanso ajustado (%s)' % rs, rs == "Agachamento Livre:2'|Cadeira Extensora:1'")
    pg.evaluate("kbFix('regra',semanas[0].id)")
    ck('regra aplicada na obs', pg.evaluate("semanas[0].dias.every(d=>{const b=d.blocos.find(x=>x.id==='pri');return !b||/progress[aã]o dupla/i.test(b.obs)})"))
    al2 = pg.evaluate("kbAnaliseDados(semanas[0]).alertas.filter(a=>a.fix).length")
    ck('alertas com ação somem (%s)' % al2, al2 == 0)
    pg.evaluate("kbDesfazer();kbDesfazer()")
    ck('Ctrl+Z desfaz as correções', pg.evaluate("kbAnaliseDados(semanas[0]).alertas.filter(a=>a.fix).length") == 2)
    ck('sem pageerror', not errs)
    if errs: print(errs[:3])
    b.close()
sys.exit(0 if all(r[1] for r in R) else 1)
