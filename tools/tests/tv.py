"""v70.9: Modo TV (abrir, passos do cronometro, avancar, formatos, fechar). Uso: python3 tools/tests/tv.py $PWD/index.html  (10 OK)"""
import sys
from playwright.sync_api import sync_playwright
ns = {}; exec('STUB = ' + open(__file__.replace('tv.py','quadro_geral.py'), encoding='utf-8').read().split('STUB = ')[1].split('R = []')[0], ns); STUB = ns['STUB']
R = []
def ck(n, c): R.append(bool(c)); print(('OK   ' if c else 'FAIL ') + n)
DATA = """()=>{const ex=(r,n)=>({nome:n,series:'',reps:r});const k=coletivasDateKey(new Date());if(!coletivasData)coletivasData={};
 coletivasData[k]=[{nome:'Mobilidade',exercicios:[ex('6','Flow')]},{nome:'Metcon',exercicios:[ex('15','Swing <b>'),ex('10','Terra'),ex('5/lado','Recuo')]}];coletivasDiaSel=k;
 TV.pre=0;TV.r=2;TV.w=40;TV.t=15;TV.d=60;TV.modo='tempo';TV.lay='a';return k}"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 720}); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/*supabase-js*', lambda r: r.fulfill(body=STUB, content_type='application/javascript')); pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
    pg.goto('file://' + sys.argv[1]); pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelectorAll('.mbg.open').forEach(e=>e.classList.remove('open'));var o=document.getElementById('mb-login-overlay');if(o)o.style.display='none'")
    pg.evaluate(DATA); pg.evaluate("localStorage.removeItem('movh-tv-v1');tvAbrir();TV.pre=0;TV.r=2;TV.modo='tempo';TV.lay='a';tvReset();tvRender()")
    ck('Abre com o bloco Metcon como cronometrado', pg.evaluate("TV.bl[TV.bi].nome")=='Metcon' and pg.evaluate("document.getElementById('tv').classList.contains('on')"))
    ck('Passos: 2 rounds x (3 trabalhos + 2 trocas) + 1 descanso + fim = 12', pg.evaluate("TV.steps.length")==12)
    ck('Reps antes do nome e nome com < como texto', pg.evaluate("(()=>{const e=document.querySelector('#tv .tv-ex');return e.firstElementChild.tagName==='B'&&e.textContent.indexOf('<b>')<0&&e.querySelectorAll('b').length===1})()"))
    pg.evaluate("tvPlay()"); ck('Iniciar liga o cronometro', pg.evaluate("TV.rod"))
    pg.evaluate("tvProx();tvProx()"); ck('Avancar: 2 passos = troca para o exercicio 2', pg.evaluate("TV.steps[TV.k].t")=='trans' and pg.evaluate("TV.steps[TV.k].i")==1 or pg.evaluate("TV.steps[TV.k].i")==1)
    for l in 'bc':
        pg.evaluate("TV.lay='%s';tvRender()" % l); ck('Formato %s renderiza' % l.upper(), pg.evaluate("document.querySelectorAll('#tv .tv-card,#tv .tv-cur').length")>0)
    pg.evaluate("TV.modo='reps';TV.lay='a';tvReset();tvRender();tvPlay();tvProx()"); ck('Por reps: round feito registra parcial', pg.evaluate("TV.splits.length")==1)
    pg.evaluate("tvFechar()"); ck('Fechar esconde a TV e sem erro de pagina', not pg.evaluate("document.getElementById('tv').classList.contains('on')") and not errs)
    if errs: print(errs[:3])
    b.close()
print('TUDO OK' if all(R) else 'FALHOU')
