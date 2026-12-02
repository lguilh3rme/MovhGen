"""v70.5: Personal com chips de alunos + Incluir (existente ou novo, aviso de duplicado). Uso: python3 tools/tests/personal_chips.py $PWD/index.html  (6 OK)"""
import sys
from playwright.sync_api import sync_playwright
STUB = open(__file__.replace('personal_chips.py','quadro_geral.py'), encoding='utf-8').read().split('STUB = ')[1].split('R = []')[0]
ns = {}; exec('STUB = ' + STUB, ns); STUB = ns['STUB']
R = []
def ck(n, c): R.append((n, bool(c))); print(('OK   ' if c else 'FAIL ') + n)
JS = """async()=>{
 mbProfessor={id:'p1',nome:'Teste'};
 const mk=(id,nome)=>({id:id,nome:nome,ativo:true,protosInativos:[]});
 mbAlunos=[mk('c1','Cristian P C'),mk('v1','Vinicius Dantas'),mk('m1','Marcos'),mk('x1','Ana Lima')]; mbPainelAlunos=mbAlunos;
 personalIds=new Set(['c1','v1']); pcAulas=[{aluno_id:'v1',data:'2026-11-24',chave:'pacote',exercicio:'8',carga:'528',obs:'',feito:true},{aluno_id:'v1',data:'2026-11-24',chave:'aula',exercicio:'',carga:'',obs:'',feito:true}];
 personalAlunoId='v1'; coletivasModo='personal'; coletivasData={}; coletivasSujo=false;
 coletivasRenderModo();
 const box=document.getElementById('coletivas-modo').innerText;
 personalPainel='novo'; coletivasRenderModo();
 const pn=document.getElementById('coletivas-painel').innerHTML;
 // incluir existente (Marcos) sem criar cadastro
 let criou=0; const ch={eq:()=>ch,maybeSingle:async()=>({data:null}),select:()=>ch}; ch.then=r=>r({data:[]});
 mbClient.from=(t)=>({select:()=>ch,insert:()=>{criou++;return ch}});
 mbCarregarAlunos=async()=>{}; window.personalCarregar=async()=>{};
 document.getElementById('pn-nome').value='marcos'; await personalCriarAluno();
 const incl=[personalAlunoId, personalIds.has('m1'), criou];
 // novo com nome parecido: confirm cancelado => nao cria
 let conf=null; window.confirm=m=>{conf=m;return false};
 personalPainel='novo'; coletivasRenderModo(); document.getElementById('pn-nome').value='Marcos Silva'; await personalCriarAluno();
 return {box:box, pn:pn, incl:incl, conf:conf, criou:criou};
}"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2); pg.set_default_timeout(15000)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/*supabase-js*', lambda r: r.fulfill(body=STUB, content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
    pg.goto('file://' + sys.argv[1]); pg.wait_for_timeout(1200)
    r = pg.evaluate(JS)
    ck('Chips: só quem está no Personal (Cristian, Vinicius), sem Marcos/Ana', 'Cristian' in r['box'] and 'Vinicius' in r['box'] and 'Marcos' not in r['box'] and 'Ana' not in r['box'])
    ck('Chip do Vinicius mostra 1/8', '1/8' in r['box'])
    ck('Botão ＋ Incluir presente', 'Incluir' in r['box'])
    ck('Painel lista só cadastrados fora do Personal (Marcos, Ana)', 'value="Marcos"' in r['pn'] and 'value="Ana Lima"' in r['pn'] and 'value="Cristian P C"' not in r['pn'])
    ck('Incluir nome existente seleciona e não cria cadastro', r['incl'] == ['m1', True, 0])
    ck('Nome parecido pede confirmação e não cria', r['conf'] and 'Marcos' in r['conf'] and r['criou'] == 0)
    ck('sem erro de página', not errs)
print('FAIL' if any(not c for _, c in R) else 'TUDO OK')
