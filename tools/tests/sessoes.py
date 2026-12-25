"""v70.7: biblioteca de sessoes (copiar um dia de qualquer protocolo). Uso: python3 tools/tests/sessoes.py $PWD/index.html [print.png]  (7 OK)"""
import sys
from playwright.sync_api import sync_playwright
STUB = open(__file__.replace('sessoes.py','quadro_geral.py'), encoding='utf-8').read().split('STUB = ')[1].split('R = []')[0]
ns = {}; exec('STUB = ' + STUB, ns); STUB = ns['STUB']
R = []
def ck(n, c): R.append((n, bool(c))); print(('OK   ' if c else 'FAIL ') + n)
SETUP = """async()=>{
 mbProfessor={id:'p1',nome:'Teste'};
 const ex=(n,s)=>({nome:n,url:'',series:s,rest:'60s',obs:'',cj:null});
 const dia=(id,nome,ds,exs)=>({id:id,nome:nome,diaSemana:ds,blocos:[{id:'pri',nome:'Principal',exercicios:exs,conjGroups:[]}]});
 const inf=[ex('Agachamento livre','4x8'),ex('RDL','3x10'),ex('Leg press','3x12'),ex('Panturrilha','3x15')];
 const sup=[ex('Supino <reto>','4x8'),ex('Remada curvada','4x10')];
 const proto=(a,ativo,dias)=>({id:'pr-'+a,aluno_id:a,nome:'Base',ativo:ativo,data_inicio:'2026-12-01',conteudo:{semanas:[{id:'x',nome:'Base',dias:dias}]}});
 const P=[proto('a1',true,[dia('x1','Inferiores','Segunda',inf)]),proto('a2',true,[dia('x2','Inferiores','Segunda',inf),dia('x3','Superiores','Terça',sup)]),proto('a3',false,[dia('x4','Vazio','',[])])];
 const q=d=>{const o={then:r=>r({data:d,error:null})};o.eq=()=>o;o.select=()=>o;o.order=()=>o;return o;};
 mbClient.from=t=>q(t==='protocolos'?P:t==='alunos'?[{id:'a1',nome:'Ana'},{id:'a2',nome:'Bia'},{id:'a3',nome:'Caio'}]:[]);
 window.__P=JSON.stringify(P); window.__Pref=P;
 const s=semanas[0]; s.dias[0].diaSemana='Segunda'; window.__n=s.dias.length;
 await bsAbrir(s.id);
}"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2); pg.set_default_timeout(15000)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/*supabase-js*', lambda r: r.fulfill(body=STUB, content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
    pg.goto('file://' + sys.argv[1]); pg.wait_for_timeout(1200)
    pg.evaluate("document.querySelectorAll('.mbg.open').forEach(e=>e.classList.remove('open'));var o=document.getElementById('mb-login-overlay');if(o)o.style.display='none'")
    pg.evaluate(SETUP)
    n = lambda: pg.locator('#bs-lista .bs-item').count()
    txt = pg.locator('#bs-lista').inner_text()
    if len(sys.argv) > 2: pg.screenshot(path=sys.argv[2])
    ck('Sessoes iguais agrupadas e dia vazio fora (2 itens + 3 modelos MOVH)', n() == 5 and 'Ana, Bia' in txt and 'Híbrido base' in txt)
    ck('Nome com < aparece como texto', 'Supino <reto>' in pg.locator('#bs-lista').text_content())
    pg.fill('#bs-q', 'remada bia'); ck('Busca por exercicio + aluno', n() == 1)
    pg.fill('#bs-q', 'zzz'); ck('Busca sem resultado avisa', n() == 0 and 'Nenhuma' in pg.locator('#bs-lista').inner_text())
    pg.fill('#bs-q', 'agachamento'); pg.click('#bs-lista .bs-item button')
    r = pg.evaluate("()=>{const s=semanas[0],d=s.dias[s.dias.length-1];const igual=JSON.stringify(window.__Pref)===window.__P;d.blocos[0].exercicios[0].nome='MUDOU';return {n:s.dias.length-window.__n,id:d.id,ids:new Set(s.dias.map(x=>x.id)).size===s.dias.length,ds:d.diaSemana,igual:igual,orig:window.__Pref[0].conteudo.semanas[0].dias[0].blocos[0].exercicios[0].nome,sujo:_pbDirty,aberto:document.getElementById('modal-sessoes').classList.contains('open')}}")
    ck('Copia vira dia novo com id unico e modal fecha', r['n'] == 1 and r['ids'] and not r['aberto'])
    ck('Origem intacta; dia da semana ocupado fica em branco', r['igual'] and r['orig'] == 'Agachamento livre' and r['ds'] == '')
    ck('Editor marcado como alterado, sem erro na pagina', r['sujo'] and not errs)
    if errs: print(errs[:3])
    b.close()
print('TUDO OK' if all(c for _, c in R) else 'FALHOU')
