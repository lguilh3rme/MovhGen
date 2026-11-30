"""v70.3: controle de aulas do Personal (pacote, contagem, dupla, Início). Uso: python3 tools/tests/aulas_personal.py $PWD/index.html  (8 OK)"""
import sys
from playwright.sync_api import sync_playwright
STUB = open(__file__.replace('aulas_personal.py','quadro_geral.py'), encoding='utf-8').read().split('STUB = ')[1].split('R = []')[0]
ns = {}; exec('STUB = ' + STUB, ns); STUB = ns['STUB']
R = []
def ck(n, c): R.append((n, bool(c))); print(('OK   ' if c else 'FAIL ') + n)
JS = """async()=>{
 mbProfessor={id:'p1',nome:'Teste'};
 const iso=n=>pcIso(new Date(Date.now()+n*86400000));
 const mk=(id,nome)=>({id:id,nome:nome,ativo:true,protosInativos:[],acesso_fim:iso(40)});
 mbPainelAlunos=[mk('c1','Cristian P C'),mk('v1','Vinicius Dantas'),mk('p1x','Paulo Marcelo')]; mbAlunos=mbPainelAlunos;
 const ini=iso(-10);
 const aula=(a,d,f)=>({aluno_id:a,data:d,chave:'aula',exercicio:'',carga:'',obs:'',feito:f});
 pcAulas=[{aluno_id:'c1',data:ini,chave:'pacote',exercicio:'8',carga:'528',obs:'',feito:true},
  {aluno_id:'v1',data:ini,chave:'pacote',exercicio:'8',carga:'480',obs:'p1x',feito:true},{aluno_id:'p1x',data:ini,chave:'pacote',exercicio:'8',carga:'480',obs:'v1',feito:true},
  aula('c1',ini,true),aula('c1',iso(-8),true),aula('c1',iso(-6),false),aula('c1',iso(-3),true),aula('c1',iso(-14),true),
  aula('v1',ini,true),aula('p1x',ini,true)];
 const s=pcStatus('c1'), v=pcStatus('v1');
 // marcar com mock do cliente: dupla escreve nos dois
 const calls=[]; const ch={eq:()=>ch}; ch.then=r=>r({}); mbClient.from=()=>({upsert:async r=>{calls.push(r.aluno_id);return {}},delete:()=>ch});
 personalAlunoId='v1'; coletivasData={}; coletivasModo='personal'; personalPainel='aulas';
 await pcToggle(iso(-2));
 homeVivo=true; homeRender();
 return {s:[s.dadas,s.total,s.faltas,s.antes,s.rest], v:[v.dadas,v.par], dupla:calls.sort().join(','), pos:[pcStatus('v1').dadas,pcStatus('p1x').dadas],
   painel:document.getElementById('coletivas-painel').innerHTML, home:document.getElementById('home-grid').innerText};
}"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2); pg.set_default_timeout(15000)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/*supabase-js*', lambda r: r.fulfill(body=STUB, content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
    pg.goto('file://' + sys.argv[1]); pg.wait_for_timeout(1200)
    r = pg.evaluate(JS)
    ck('Cristian: 3 dadas de 8, 1 falta, 1 antes do pacote, restam 5', r['s'] == [3, 8, 1, 1, 5])
    ck('Dupla: pacote com par', r['v'] == [1, 'p1x'])
    ck('Marcar aula na dupla grava os dois alunos', r['dupla'] == 'p1x,v1')
    ck('Depois de marcar: os dois com 2 aulas', r['pos'] == [2, 2])
    ck('Painel mostra contador e calendário', '/8 aulas' in r['painel'] and 'pc-d' in r['painel'] and '✅' in r['painel'])
    ck('Início: cartão Pacotes do personal', 'Pacotes do personal' in r['home'] and 'Cristian' in r['home'])
    ck('Início: vencimento do pacote em 20 dias não vira tarefa', 'renovar' not in r['home'])
    ck('sem erro de página', not errs)
    pg.evaluate("()=>{nav('coletivas');coletivasModo='personal';personalPainel='aulas';coletivasData={};renderColetivas();}")
    pg.wait_for_timeout(500)
    pg.screenshot(path=sys.argv[2] if len(sys.argv) > 2 else '/dev/null')
    print(errs)
print('FAIL' if any(not c for _, c in R) else 'TUDO OK')
