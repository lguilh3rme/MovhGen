"""Miniatura de vídeo: desligada não muda nada; ligada aplica; falha volta ao botão; Gerador grava a escolha.
Uso: python3 tools/tests/video_thumb.py <app.html> <index.html> [pasta_prints]"""
import sys, io
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
D=__file__.replace('video_thumb.py','')
STUB=open(D+'app_header.py',encoding='utf-8').read().split('STUB = """')[1].split('"""')[0]
GSTUB=open(D+'gpage.py',encoding='utf-8').read().split('STUB="""')[1].split('"""')[0]
im=Image.new('RGB',(320,180),(0,0,0)); g=ImageDraw.Draw(im); g.rectangle([110,0,210,180],fill=(70,82,104)); g.ellipse([145,35,175,65],fill=(210,212,220)); g.line([160,65,160,120],fill=(210,212,220),width=10); g.line([125,82,195,82],fill=(210,212,220),width=8); g.line([160,120,135,165],fill=(210,212,220),width=10); g.line([160,120,185,165],fill=(210,212,220),width=10)
buf=io.BytesIO(); im.save(buf,'PNG'); PNG=buf.getvalue()
ok=fail=0
def chk(n,c,x=''):
    global ok,fail
    if c: ok+=1; print('OK  ',n)
    else: fail+=1; print('FAIL',n,x)
RENDER="""()=>{const ex=(n,id,o)=>({nome:n,series:'3×10-12',rest:"1'",obs:o||'',url:'https://www.youtube.com/shorts/'+id,reg:'carga'});
 const t=document.getElementById('tDashConteudo');
 t.innerHTML=aRenderExercicios({id:'pri',nome:'Força',conjGroups:{},exercicios:[ex('Back Squat','boaaaaaaaaa'),ex('Mesa Flexora','boabbbbbbbb'),ex('Video com falha','ruimccccccc')]},null,'m',1,8)
  +'<div class="bloco bloco-ativ"><div class="exl">'+aRenderExercicios({id:'atv',nome:'Ativação',conjGroups:{},exercicios:[ex('Cat Cow','boaddddddddd')]},null,'a',1,8)+'</div></div>';
 let e=t; while(e&&e!==document.body){if(getComputedStyle(e).display==='none')e.style.display='block';e=e.parentElement}
 ['authScreen','loadingScreen'].forEach(i=>{const x=document.getElementById(i);if(x)x.style.display='none'})}"""
EST="()=>[...document.querySelectorAll('#tDashConteudo .ec')].map(c=>{const v=c.querySelector('.vbtn');return [v.classList.contains('vt-on'),!!v.querySelector('img.vimg'),Math.round(c.getBoundingClientRect().height),!!v.dataset.emb]})"
with sync_playwright() as p:
    b=p.chromium.launch(); pasta=sys.argv[3] if len(sys.argv)>3 else None
    pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/*supabase-js*',lambda r:r.fulfill(body=STUB,content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    pg.route('**/i.ytimg.com/**',lambda r:r.fulfill(status=404,body='') if '/ruim' in r.request.url else r.fulfill(body=PNG,content_type='image/png'))
    pg.goto('file://'+sys.argv[1]+'?treino=abc123'); pg.wait_for_timeout(1800)
    pg.evaluate(RENDER); pg.wait_for_timeout(500); off=pg.evaluate(EST)
    chk('desligado: nenhum cartão muda, nenhuma imagem',all(not a and not i for a,i,h,e in off),off)
    if pasta: pg.locator('#tDashConteudo').screenshot(path=pasta+'/off.png')
    pg.evaluate("()=>{localStorage.setItem('movh-vthumb','1');aThumbAplicar()}"); pg.wait_for_timeout(700); on=pg.evaluate(EST)
    chk('ligado: 2 cartões com miniatura',on[0][:2]==[True,True] and on[1][:2]==[True,True],on)
    chk('imagem com falha volta ao botão',on[2][:2]==[False,False],on)
    chk('ativação continua com botão',on[3][:2]==[False,False],on)
    chk('cartão não cresce',all(on[i][2]<=off[i][2] for i in range(4)),[off,on])
    if pasta: pg.locator('#tDashConteudo').screenshot(path=pasta+'/on.png')
    pg.locator('#tDashConteudo .vbtn.vt-on').first.click(); pg.wait_for_timeout(300)
    chk('toque na miniatura abre o vídeo',pg.evaluate("getComputedStyle(document.getElementById('a-video-modal')).display!=='none'"))
    pg.evaluate("()=>{const m=document.getElementById('a-video-modal');m.style.display='none';localStorage.setItem('movh-vthumb','0');aThumbAplicar()}"); pg.wait_for_timeout(300)
    chk('desligar volta ao original',pg.evaluate(EST)==off,pg.evaluate(EST))
    pg.evaluate("""()=>{aThumbLido=false;aProtocolo={professor_id:'p1'};aClient.from=()=>({select(){return this},eq(){return this},maybeSingle(){return Promise.resolve({data:{config:{video_thumb:true}},error:null})}});return aThumbRemoto()}"""); pg.wait_for_timeout(700)
    chk('escolha do banco é aplicada',pg.evaluate(EST)[0][:2]==[True,True])
    chk('app sem erro de JS',not errs,errs)
    pg=b.new_page(viewport={'width':1200,'height':800}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('**/*supabase-js*',lambda r:r.fulfill(body=GSTUB,content_type='application/javascript'))
    pg.route('**/fonts.googleapis.com/**',lambda r:r.abort())
    pg.goto('file://'+sys.argv[2]); pg.wait_for_timeout(1500)
    r=pg.evaluate("""async()=>{let row={config:{logo_login:{c:'x'},pix:{ativo:true}}};
      mbClient.from=()=>({select(){return this},eq(){return this},maybeSingle(){return Promise.resolve({data:row,error:null})},upsert(n){row={config:n.config};return Promise.resolve({error:null})}});
      mbProfessor={id:'p1'}; nav('export'); await vtSalvar(true); const a=JSON.parse(JSON.stringify(row.config)); await vtSalvar(false); await vtSalvar(true); return [a,row.config,document.getElementById('vt-mini').getAttribute('aria-pressed')]}""")
    chk('Gerador grava sem apagar logo e Pix',r[0].get('video_thumb') is True and 'logo_login' in r[0] and 'pix' in r[0],r)
    chk('interruptor marca a escolha',r[2]=='true',r)
    if pasta: pg.locator('#page-export .exp-box').first.screenshot(path=pasta+'/gerador.png')
    pv=pg.evaluate("()=>{localStorage.setItem('movh_vthumb','1');const a=alunoPreviewHTML(semanas[0].dias[0].id);localStorage.setItem('movh_vthumb','0');const b=alunoPreviewHTML(semanas[0].dias[0].id);return [a.includes('window._movhPrevThumb=true;'),b.includes('window._movhPrevThumb=false;')]}")
    chk('prévia "Ver como aluno" segue o interruptor',pv==[True,True],pv)
    chk('Gerador sem erro de JS',not errs,errs)
    b.close()
print(f'OK={ok} FAIL={fail}'); sys.exit(1 if fail else 0)
