"""v70.4: Início — rascunhos agrupados, KPI que pulsa o aluno, aula de hoje em 1 toque. Uso: python3 tools/tests/inicio_v2.py $PWD/index.html [print.png]  (7 OK)"""
import sys
from playwright.sync_api import sync_playwright
STUB = open(__file__.replace('inicio_v2.py','quadro_geral.py'), encoding='utf-8').read().split('STUB = ')[1].split('R = []')[0]
ns = {}; exec('STUB = ' + STUB, ns); STUB = ns['STUB']
R = []
def ck(n, c): R.append((n, bool(c))); print(('OK   ' if c else 'FAIL ') + n)
JS = """async()=>{
 mbProfessor={id:'p1',nome:'Guilherme'};
 const iso=n=>pcIso(new Date(Date.now()+n*86400000));
 const mk=(id,nome,x)=>Object.assign({id:id,nome:nome,ativo:true,protosInativos:[],acesso_fim:iso(30)},x||{});
 const ras=(id,nome)=>mk(id,nome,{protocoloAtivo:{data_inicio:iso(-10),_conteudo:{semanas:[{duracaoSemanas:20}]}},protosInativos:[{id:'r'+id,data_inicio:iso(-1)}]});
 const venc=(id,nome)=>mk(id,nome,{acesso_fim:iso(3),protocoloAtivo:{data_inicio:iso(-60),_conteudo:{semanas:[{nome:'Base',duracaoSemanas:8}]}}});
 mbPainelAlunos=[ras('a1','Felipe'),ras('a2','Hellen'),ras('a3','João'),ras('a4','Jocimar'),venc('a5','Paulo Marcelo'),mk('v1','Vinicius Dantas')];
 mbAlunos=mbPainelAlunos;
 pcAulas=[{aluno_id:'v1',data:iso(-6),chave:'pacote',exercicio:'8',carga:'480',obs:'a5',feito:true},{aluno_id:'a5',data:iso(-6),chave:'pacote',exercicio:'8',carga:'480',obs:'v1',feito:true}];
 const calls=[]; const ch={eq:()=>ch}; ch.then=r=>r({}); mbClient.from=()=>({upsert:async r=>{calls.push(r.aluno_id);return {}},delete:()=>ch});
 homeVivo=true; homeRender();
 const g=document.getElementById('home-grid');
 const chip=g.querySelector('.hm-f button[data-f="r"]');
 const out={rasc:!!chip&&/Rascunhos 4/.test(chip.textContent), nrows:g.querySelectorAll('.hm-tr[data-r="1"]').length};
 const k=[...document.querySelectorAll('#home-kpis .hm-k')].find(b=>/vence ≤7d/.test(b.textContent));
 out.kids=k.dataset.ids; k.click(); await new Promise(r=>setTimeout(r,200));
 out.pulso=g.querySelectorAll('.hm-pulse').length;
 const btn=[...g.querySelectorAll('.hm-it .btn')].find(b=>/✅ Hoje/.test(b.textContent));
 out.temBtn=!!btn; btn.click(); await new Promise(r=>setTimeout(r,300));
 out.calls=calls.sort().join(','); out.pos=[pcStatus('v1').dadas,pcStatus('a5').dadas]; out.lbl=/✓ hoje/.test(g.innerText);
 return out;
}"""
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}, device_scale_factor=2); pg.set_default_timeout(15000)
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('**/*supabase-js*', lambda r: r.fulfill(body=STUB, content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**', lambda r: r.abort())
    pg.goto('file://' + sys.argv[1]); pg.wait_for_timeout(1200)
    o = pg.evaluate(JS)
    ck('Filtro Rascunhos com os 4 alunos', o['rasc'] and o['nrows'] == 4)
    ck('KPI vence ≤7d aponta o aluno (Paulo Marcelo)', o['kids'] == 'a5')
    ck('Clicar no KPI pulsa a linha do aluno', o['pulso'] >= 1)
    ck('Cartão de pacotes tem botão ✅ Hoje', o['temBtn'])
    ck('Aula de hoje na dupla grava os dois', o['calls'] == 'a5,v1')
    ck('Contador da dupla subiu para 1', o['pos'] == [1, 1] and o['lbl'])
    ck('sem erro de página', not errs)
    pg.screenshot(path=sys.argv[2] if len(sys.argv) > 2 else '/dev/null'); print(o, errs)
print('FAIL' if any(not c for _, c in R) else 'TUDO OK')
