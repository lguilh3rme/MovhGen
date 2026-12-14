"""App do aluno: dia sem treino não sugere adiantar; só oferece recuperar treino sem registro.
Uso: python3 tools/tests/descanso.py <app.html> [pasta_prints]  (8 OK)"""
import sys, datetime
from playwright.sync_api import sync_playwright
STUB=open(__file__.replace('descanso.py','app_header.py'),encoding='utf-8').read().split('STUB = """')[1].split('"""')[0]
pasta=sys.argv[2] if len(sys.argv)>2 else None
ok=0; fail=0
def chk(n,c,x=''):
    global ok,fail
    if c: ok+=1; print('OK  ',n)
    else: fail+=1; print('FAIL',n,x)
# terça 15/12/2026; semana começa na segunda 14/12
MONTAR="""(feitos)=>{
  aDataSelecionadaISO=null; aDiaSubstituto=null;
  const dia=(id,n)=>({id:id,nome:n,diaSemana:n,blocos:[{id:'b'+id,nome:'Força',exercicios:[{nome:'Agachamento',series:'3x10'}]}]});
  aSemanasAtual=[{id:'s1',nome:'Base',fase:'base',duracaoSemanas:8,dias:[dia('d1','Segunda'),dia('d2','Quarta'),dia('d3','Sexta')]}];
  aProtoAtual={data_inicio:'2026-11-30',conteudo:{semanas:aSemanasAtual}};
  aAgendaAtual=aCalcularAgendaHoje(aProtoAtual,aSemanasAtual);
  aDatasTreinadas=new Set(feitos);
  document.getElementById('tDashConteudo').innerHTML=aMontarDashboardHoje(aSemanasAtual,aAgendaAtual);
  return document.getElementById('tDashConteudo').textContent;
}"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.set_fixed_time(datetime.datetime(2026,12,15,10,0))
    pg.route('**/*supabase-js*',lambda r:r.fulfill(body=STUB,content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    pg.goto('file://'+sys.argv[1]+'?treino=abc123'); pg.wait_for_timeout(1800)
    def foto(nome):
        if pasta: pg.locator('#tDashConteudo').screenshot(path=pasta+'/'+nome+'.png')
    t=pg.evaluate(MONTAR,['2026-12-14'])
    chk('segunda feita: descanso e semana em dia','Hoje é dia de descanso' in t and 'em dia' in t,t)
    chk('mostra o próximo treino (quarta)','Próximo: quarta' in t,t)
    chk('não fala em adiantar','adiantar' not in t,t)
    foto('1-em-dia')
    t=pg.evaluate(MONTAR,['2026-12-09'])
    chk('faltou segunda: oferece recuperar','O treino de segunda ficou sem registro' in t,t)
    foto('2-faltou')
    pg.get_by_role('button',name='Fazer o treino de segunda').click()
    t=pg.evaluate("document.getElementById('tDashConteudo').textContent")
    chk('botão abre o treino de segunda','Agachamento' in t and 'fora da rotina' in t,t[:200])
    t=pg.evaluate(MONTAR,[])
    chk('quem nunca registra não vê falta','ficou sem registro' not in t and 'descanso' in t,t)
    t=pg.evaluate(MONTAR,['2026-12-15'])
    chk('treinou hoje no lugar de segunda: sem pendência','ficou sem registro' not in t,t)
    chk('sem erro de JS',not errs,errs)
    b.close()
print(f'OK={ok} FAIL={fail}'); sys.exit(1 if fail else 0)
