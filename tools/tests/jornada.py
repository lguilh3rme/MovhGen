"""v70.6: Jornada (ciclo de 12 semanas) nas Coletivas. Uso: python3 tools/tests/jornada.py $PWD/index.html [png]  (6 OK)"""
import sys
from playwright.sync_api import sync_playwright
STUB = open(__file__.replace('jornada.py','quadro_geral.py'), encoding='utf-8').read().split('STUB = ')[1].split('R = []')[0]
ns = {}; exec('STUB = ' + STUB, ns); STUB = ns['STUB']
R = []
def ck(n, c): R.append((n, bool(c))); print(('OK   ' if c else 'FAIL ') + n)
JS = """()=>{
 const t=(y,m,d)=>{coletivasSemanaAtual=new Date(y,m,d); return colJornadaHtml();};
 const a=t(2026,11,7), b=t(2026,11,14), c=t(2026,11,28), d=t(2027,2,1), e=t(2027,1,22);
 mbProfessor={id:'p1',nome:'Teste'}; mbAlunos=[]; coletivasModo='coletivas'; coletivasSemanaAtual=new Date(2026,11,14); coletivasRenderModo();
 const pn=document.getElementById('coletivas-painel');
 return {a:a,b:b,c:c,d:d,e:e,painel:pn?pn.innerText:'',vis:pn?pn.style.display:''};
}"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 700}, device_scale_factor=2); pg.set_default_timeout(15000)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/*supabase-js*', lambda r: r.fulfill(body=STUB, content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
    pg.goto('file://' + sys.argv[1]); pg.wait_for_timeout(1200)
    r = pg.evaluate(JS)
    ck('Semana 1 em 07/12', 'semana 1 de 12' in r['a'] and 'reps base' in r['a'])
    ck('Semana 2 em 14/12: densidade', 'semana 2 de 12' in r['b'] and 'densidade' in r['b'])
    ck('Semana 4 em 28/12: reteste e alívio', 'semana 4 de 12' in r['c'] and 'reteste' in r['c'])
    ck('Semana 12 em 22/02: teste', 'semana 12 de 12' in r['e'] and 'teste' in r['e'])
    ck('Depois do ciclo (01/03): fora do ciclo', 'fora do ciclo' in r['d'])
    ck('Painel das Coletivas mostra a jornada e sem erro de página', 'semana 2 de 12' in r['painel'] and r['vis'] == 'block' and not errs)
    pg.evaluate("()=>{nav('coletivas');coletivasModo='coletivas';coletivasSemanaAtual=new Date(2026,11,14);renderColetivas();}")
    pg.wait_for_timeout(500)
    pg.screenshot(path=sys.argv[2] if len(sys.argv) > 2 else '/dev/null')
print('FAIL' if any(not c for _, c in R) else 'TUDO OK')
