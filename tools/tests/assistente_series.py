"""App: barra do assistente registra série no modo aberto e conta voltas do híbrido. Uso: python3 tools/tests/assistente_series.py <app.html> [print.png]"""
import sys
from playwright.sync_api import sync_playwright
D=__file__.rsplit('/',1)[0]+'/'
STUB=open(D+'app_header.py',encoding='utf-8').read().split('STUB = """')[1].split('"""')[0]
F=[]
def ok(c,m):
    print(('OK ' if c else 'FAIL ')+m)
    if not c: F.append(m)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':700},device_scale_factor=2 if len(sys.argv)>2 else 1); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/*supabase-js*',lambda r:r.fulfill(body=STUB,content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    pg.goto('file://'+sys.argv[1]+'?treino=abc123'); pg.wait_for_timeout(1500)
    pg.evaluate("""()=>{window._movhPreview=true;
      const c=document.getElementById('tDashConteudo');
      const ex=(n)=>({nome:n,series:'3×6-8',rest:"1'",reg:'carga'});
      const forca=aRenderExercicios({id:'f',conjGroups:{},exercicios:[ex('Back Squat'),ex('Prancha')]},null,'f',1,8);
      c.innerHTML='<div class="bloco"><div class="bh"><span class="bt">Força</span></div><div class="exl">'+forca+'</div></div><div class="bloco bloco-cond" id="bloco-h" data-voltas="4"><div class="bh"><span class="bt">Condicionamento</span></div></div>';
      let e=c; while(e&&e!==document.body){ if(getComputedStyle(e).display==='none') e.style.display='block'; e=e.parentElement; }
      ['authScreen','loadingScreen'].forEach(i=>{const x=document.getElementById(i);if(x)x.style.display='none'});
      aXoBarraProximo(); }""")
    bar=lambda: pg.inner_text('#aXoNext')
    pg.click('#aXoNext .xo-btn'); pg.wait_for_timeout(400)
    ok('Série 1/3' in bar() and 'Back Squat' in bar(), 'aberto: barra continua e pede a série: '+bar().replace('\n',' · '))
    ok(pg.evaluate("document.querySelectorAll('.ec.ec-agora').length")==1,'exercício atual pulsando')
    if len(sys.argv)>2: pg.screenshot(path=D+'/../../'+sys.argv[2])
    pg.click('#aXoNext .xo-btn'); pg.wait_for_timeout(400)
    ok('Série 2/3' in bar(),'toque na barra registra a série')
    for _ in range(12):
        if 'Volta' in bar(): break
        pg.click('#aXoNext .xo-btn'); pg.wait_for_timeout(900)
    ok('Volta 1 de 4' in bar(),'depois da força vem o contador de voltas: '+bar().replace('\n',' · '))
    ok('Começar' in bar(),'híbrido começa o cronômetro'); pg.click('#aXoNext .xo-btn'); ok(pg.is_visible('#aHibT'),'cronômetro correndo'); ok(pg.evaluate("aVoltasDaSemana({tipo:'Híbrido',formato:'4 voltas',desc:'Sem 4: 3 voltas · Sem 5-7: 5 voltas'},6)")==5,'voltas da semana'); pg.evaluate("window.aNomesMapa={'Back Squat':{pt:'Agachamento',en:'Back Squat'}}; localStorage.setItem('movh-nomes','pt'); aNomesAplicar()"); ok('Agachamento' in pg.inner_text('#tDashConteudo') and pg.evaluate("aXoInfo(document.querySelector('.ec').id).nome")=='Back Squat','PT só na exibição')
    pg.click('#aXoNext .xo-btn'); ok('Volta 2 de 4' in bar(),'conta volta')
    pg.click('#aXoNext .xn-menos'); ok('Volta 1 de 4' in bar(),'desfaz volta')
    if len(sys.argv)>2: pg.screenshot(path=D+'/../../'+sys.argv[2].replace('.png','-voltas.png'))
    for _ in range(4): pg.click('#aXoNext .xo-btn')
    ok(not pg.is_visible('#aXoNext'),'fim: barra some')
    ok(not errs,'sem erro JS '+str(errs[:2]))
    b.close()
sys.exit(1 if F else 0)
