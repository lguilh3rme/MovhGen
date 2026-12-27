#!/usr/bin/env bash
# Roda a suíte inteira do MOVH e imprime só o resumo. Uso (da raiz do MovhGen): bash tools/run_all.sh
# Sai com código 1 se alguma contagem divergir do esperado. Detalhe de um teste: bash tools/run_all.sh -v
cd "$(dirname "$0")/.." || exit 1
R=$PWD; T=$R/tools/tests; X=/tmp/movh_run; V=0; [ "$1" = "-v" ] && V=1
mkdir -p "$X/app"; FAIL=0
python3 - "$R/index.html" "$X/big.js" <<'PY' || exit 1
import re,sys
s=open(sys.argv[1],encoding='utf-8').read()
open(sys.argv[2],'w').write(max(re.findall(r'<script[^>]*>(.*?)</script>',s,re.S),key=len))
PY
node --check "$X/big.js" && echo "PASS sintaxe" || { echo "FAIL sintaxe"; exit 1; }
node tools/build.js --check >/dev/null && echo "PASS build (regiao do index.html == src/app/app.js)" || { echo "FAIL build: rode node tools/build.js (ou --extract se editou o index.html direto)"; exit 1; }
node --check src/app/app.js && echo "PASS sintaxe app.js" || { echo "FAIL sintaxe app.js"; exit 1; }
node tools/export_app.js index.html tools/config.json "$X/app/app.html" | tail -1
# kbm.py abre /home/claude/movhgen/index.html
[ "$R" = /home/claude/movhgen ] || ln -sfn "$R" /home/claude/movhgen
chk(){ # nome esperado_ok esperado_fail comando...
  local n=$1 eo=$2 ef=$3; shift 3
  local out; out=$("$@" 2>&1); local o f
  if printf '%s\n' "$out" | grep -q '^OK=[0-9]* FAIL=[0-9]*'; then   # scripts node imprimem "OK=n FAIL=m"
    o=$(printf '%s\n' "$out" | grep -o '^OK=[0-9]*' | tail -1 | cut -d= -f2); f=$(printf '%s\n' "$out" | grep -o 'FAIL=[0-9]*' | tail -1 | cut -d= -f2)
  else o=$(printf '%s\n' "$out" | grep -c 'OK'); f=$(printf '%s\n' "$out" | grep -c '^FAIL'); fi
  if [ "$o" -eq "$eo" ] && [ "$f" -eq "$ef" ]; then echo "PASS $n ($o OK)"; else echo "FAIL $n (OK $o/$eo, FAIL $f/$ef)"; FAIL=1; printf '%s\n' "$out" | grep -i 'FAIL' | head -3 | cut -c1-200; fi
  [ $V = 1 ] && printf '%s\n' "$out" | tail -5
}
chk reg_all 38 0 python3 $T/reg_all.py $R/index.html $T/gpage.py $X
chk bulk 26 0 python3 $T/bulk.py $R/index.html $T/gpage.py $X
chk kbm 20 0 python3 $T/kbm.py
chk quadro_drag 15 0 python3 $T/quadro_drag.py $R/index.html
chk prox_fase 8 0 python3 $T/prox_fase.py $R/index.html
chk prox_cond 14 0 python3 $T/prox_cond.py $R/index.html
chk cp_engine 20 0 node $T/cp_engine.js $R/index.html
chk colar_v2 51 0 node $T/colar_v2.js $R/index.html
chk colar_docs 9 0 python3 $T/colar_docs.py $R/index.html
chk pf_cond 34 0 node $T/pf_cond.js $R/index.html
chk prog12 4 0 python3 $T/prog12.py $R/index.html
chk ciclo2 9 0 python3 $T/ciclo2.py $R/index.html
chk hibrido 15 0 python3 $T/hibrido.py $R/index.html
chk modos_pwa 38 0 python3 $T/modos_pwa.py $X/app
chk video_aviso 7 0 python3 $T/video_aviso.py $X/app/app.html
chk carga_sugerida 5 0 python3 $T/carga_sugerida.py $X/app/app.html
chk carga_padrao 9 0 python3 $T/carga_padrao.py $X/app/app.html
chk escada 12 0 python3 $T/escada.py $R/index.html
chk jornada_gerador 10 0 python3 $T/jornada_gerador.py $R/index.html
chk meso_espelho 12 0 python3 $T/meso_espelho.py $R/index.html
chk estados_proto 10 0 python3 $T/estados_proto.py $R/index.html
chk pix_link 1 0 python3 $T/pix_link.py $R/index.html
chk fila_recolhida 3 0 python3 $T/fila_recolhida.py $R/index.html
chk visual_v67 15 0 python3 $T/visual_v67.py $R/index.html
chk comparar_fases 5 0 python3 $T/comparar_fases.py $R/index.html
chk proxima_progride 9 0 python3 $T/proxima_progride.py $R/index.html
chk publicar_data 5 0 python3 $T/publicar_data.py $R/index.html
chk volume_musculos 9 0 python3 $T/volume_musculos.py $R/index.html
chk app_header 2 0 python3 $T/app_header.py $X/app/app.html
chk app_personal 3 0 python3 $T/app_personal.py $X/app/app.html
chk anamnese_v2 11 0 python3 $T/anamnese_v2.py $X/app/app.html
chk inicio_tarefas 11 0 python3 $T/inicio_tarefas.py $R/index.html
chk aulas_personal 8 0 python3 $T/aulas_personal.py $R/index.html
chk personal_chips 8 0 python3 $T/personal_chips.py $R/index.html
chk jornada 6 0 python3 $T/jornada.py $R/index.html
chk sessoes 8 0 python3 $T/sessoes.py $R/index.html
chk tv 10 0 python3 $T/tv.py $R/index.html
chk inicio_v2 7 0 python3 $T/inicio_v2.py $R/index.html
chk t.py_link 1 1 python3 $T/t.py $X/app/app.html   # 1 FAIL esperado (caminho de erro de propósito)
[ $FAIL = 0 ] && echo "== TUDO OK ==" || echo "== HÁ FALHAS =="
exit $FAIL
