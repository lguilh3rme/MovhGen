---
name: "movh"
description: "Tudo do MOVH: Gerador do professor, app do aluno e landing (bugs, features, PRs, deploy) em lguilh3rme/MovhGen e lguilh3rme/movh. Procedimento enxuto; o estado fica no CONTEXTO.md."
---

# MOVH — procedimento enxuto
Dono: LGuilherme (personal trainer, dev solo). Responder em português, direto, compacto. Pouco orçamento de tokens e créditos Netlify: poucas rodadas, tudo testado, um merge por repo por rodada.

## Regra de ouro: commitar o progresso SEMPRE (os tokens podem acabar a qualquer momento)
O sandbox é descartável: o que não está no GitHub some quando a sessão/conta acaba. Então:
- Depois de CADA bloco que funciona (um item concluído, um teste que passou, ~1 edição relevante), dar `git add -A && git commit -m "[skip netlify] WIP: <o que ficou pronto>"` e `git push origin HEAD` (rascunho temporário vale; squash depois). Nunca acumular várias edições só no sandbox.
- Mudança de código em andamento → branch `wip/<assunto>` (push a cada bloco); `main` só recebe o que passou nos testes. Mudança só de doc (CONTEXTO/skill) → direto no `main`.
- No `CONTEXTO.md` seção 0, manter a lista do plano com `[x]` feito / `[ ]` falta + nome da branch `wip/...` + SHA do último commit, e atualizar a cada commit. Quem retomar: `git fetch && git checkout wip/<assunto>` e seguir do primeiro `[ ]`.
- Ao concluir: PR/squash da `wip/` no `main`, apagar a branch (`git push origin --delete wip/...`), limpar a seção 0.
- Token: usar `$GITHUB_TOKEN` só em variável de ambiente; nunca gravar em arquivo, remote, commit ou resposta. Se o usuário colou o token no chat, lembrar de revogar no fim.

## Passo 0 (gastar poucos tokens)
0. ANTES de executar qualquer tarefa: gravar no `CONTEXTO.md` do MovhGen, na seção `0. EM ANDAMENTO`, data/hora + pedido + plano (2-4 linhas), e dar commit `[skip netlify]` + push direto no `main` (só docs). Assim, se a sessão acabar, outra conta retoma do ponto certo clonando o repo (estado = CONTEXTO.md; procedimento = esta skill; a conexão é o GitHub vinculado à conta + `add_repo`, não o plugin). Ao concluir, apagar a entrada e registrar o estado final nas seções certas.
1. Anexar e clonar SÓ `lguilh3rme/MovhGen` (`git clone --depth 1`, timeout ~10 min). Clonar `lguilh3rme/movh` (app) só se o app exportado mudar (compare com `cmp`); `lguilh3rme/movhtemplate` = landing (planmovh.netlify.app; planos vêm do Supabase `landing_config`, presencial fixo em `PRES`/`PL_ADAPT`). Clone anônimo é SÓ leitura: para push use `add_repo` com `access:"push"` (o clone fica em `/home/claude/<repo>`).
2. NÃO ler o CONTEXTO.md inteiro por padrão: `grep -n '^## ' CONTEXTO.md` e ler só as seções do pedido (seção 4 = regras do template, 8 = testes, 11 = pendências). O estado (versão, decisões, gotchas) mora lá; esta skill só guarda o procedimento. A seção 0 traz só o que está ATIVO; o histórico antigo (com `[ ]` ainda não triados) está em `docs/historico-secao0.md`: consultar só com `grep -n '<assunto>'`.
3. Nunca ler `index.html` inteiro (~21k linhas): `bash tools/map.sh` (regiões + prefixos, ~40 linhas), `bash tools/map.sh <termo>` (linha inicial e tamanho aproximado da função/const) e depois `sed -n 'A,Bp'`. Edição: script Python com `assert s.count(old)==1`. O app do aluno começa em `exportarComLogin` (template literal).
4b. VERIFICAÇÃO DE VERSÕES (sempre, logo depois do clone, 1 comando; o dono quer só clicar e você executa): (a) PLUGIN: `cmp /mnt/skills/plugin-files/movh/skills/movh/SKILL.md plugins/movh/skills/movh/SKILL.md` (e/ou comparar o `version` de `plugins/movh/.claude-plugin/plugin.json` com o do plugin instalado, se visível); (b) GERADOR: `grep -o \"MOVH_VER = '[^']*'\" index.html` do repo contra o `index.html` que o dono anexou ou a versão que ele disse usar; (c) APP PUBLICADO: `curl -s https://raw.githubusercontent.com/lguilh3rme/movh/main/version.json` contra o build impresso por `node tools/export_app.js index.html tools/config.json /tmp/x/app.html` (diferente = app publicado atrasado). Se QUALQUER um estiver atrás, ANTES de começar o pedido ofereça por botões (`ask_user_input_v0`, 1 pergunta, opções curtas: \"Atualizar tudo\" / \"Só o plugin\" / \"Depois\") e, ao clicar, execute sem perguntar de novo: plugin → gerar `/mnt/user-data/outputs/movh-plugin-<versão>.zip` a partir de `plugins/movh/` + `present_files`; Gerador → copiar o `index.html` do repo para outputs + `present_files`; app → publicar no `movh` (avisar ~15 créditos, é o único item que gasta). Tudo em dia: não mencione nada. Se o pedido do dono já for urgente, faça a verificação mesmo assim, em 1 linha, e siga.
4. Sincronia skill↔repo: a fonte da verdade desta skill é `plugins/movh/skills/movh/SKILL.md` no MovhGen (versão em `plugins/movh/.claude-plugin/plugin.json`). Depois do clone: `cmp /mnt/skills/plugin-files/movh/skills/movh/SKILL.md plugins/movh/skills/movh/SKILL.md`. Se diferir, SEGUIR a versão do repo e avisar o usuário para reinstalar o plugin (zip ou `/plugin marketplace update`); reinstalar também remove a skill antiga `movh-gerador`, que não existe mais: o nome do plugin e da skill é só `movh`. Mudou procedimento, regra ou agent → editar em `plugins/movh/`, subir a versão (plugin.json + marketplace.json) e incluir no PR da rodada. Estado do projeto vai no CONTEXTO.md; procedimento vai no plugin. Nunca guardar token em arquivo do repo (público).

## Regras que quebram coisas
- JS do app do aluno = `src/app/app.js` (JS puro, sem escape); depois de editar rode `node tools/build.js` (gera a região `APP_JS_BEGIN/END` do `index.html`; NUNCA editar a região direto, `build.js --extract` recupera; `run_all.sh` confere). CSS/HTML do app seguem como TEXTO dentro do template literal de `exportarComLogin()` (barra dobrada, sem crase/`${` soltos). Nunca usar `MOVH_CONFIG` no app. `movh/index.html` é GERADO: `node tools/export_app.js index.html tools/config.json /tmp/x/app.html` e copiar `index.html` + `version.json`. Se o export sair idêntico ao atual (`cmp`), não tocar no repo `movh`.
- Mudança só do Gerador → GitHub Pages, sem deploy do app. Cada deploy do `movh` custa ~15 créditos. Em 08/11 um merge com `[skip netlify]` NÃO publicou: para publicar, commit SEM a tag direto no `main` do `movh` (1 deploy, sem preview de PR) e pedir ao usuário que confira em Deploys ("Production: main@SHA"). Só mexer no app quando necessário e avisar.
- Atualizar `MOVH_VER` (rótulo do Gerador) a cada merge. Antes de mesclar no `movh`: `A_BUILD` do `index.html` == `version.json`.
- Visual: regras antigas `.vbtn` e `.ec-name-row .vbtn` usam `!important`; componente novo precisa de `!important` ou escopo (`body.classe`) e conferência por PRINT real, porque os testes não pegam layout. Em `onclick` do template evitar aspas escapadas (`==1`, não `==='1'`). Pedir/mostrar print antes de aplicar visual: Playwright 390x844 dpr 2 com o stub de `tools/tests/t.py`; o sandbox não alcança YouTube (`i.ytimg.com`), então as imagens do print são ilustrativas: avisar.
- Netlify: cada push num PR do `movh` gera Deploy Preview (~15 créditos) e o merge gera produção (~15): um único push por rodada. O sandbox não alcança movh.netlify.app; o usuário confirma em Deploys ("Production: main@SHA").
- Supabase (conector, projeto `cfanjhuzrcgxrbfmhahi`): só SELECT por padrão; escrita, DDL e deploy de Edge Function só com autorização dele; para dados reais de aluno em print, buscar um recorte pequeno (`jsonb_build_object`), nunca o protocolo inteiro.
- Mudança de banco: SQL idempotente no script de configuração do Gerador E entregue ao usuário no fim; o app deve falhar em silêncio sem a coluna/tabela.

- Fase `base` = fase única 8 sem, progressão dupla: `fatorSemanaDentroFase`/`aFatorSemanaDentroFase` devolvem fator neutro para `base` (nunca voltar a cair reps/subir descanso por semana). Protocolo novo já nasce assim (`REGRA_BASE`/`nbBase()`).
- Próxima fase: botão "✨ Próxima fase" em Protocolos do aluno → `mbSugerirProximaFase` (rascunho INATIVO; regras em `PF_MUSCULOS`/`PF_COMPOSTO`; não toca o ativo). Mudou a regra → mexer ali e no agent `movh-treino`.
- `const`/`let` usados pelo estado inicial (`let semanas=[...]`) precisam ser declarados ANTES dele (TDZ); `function` é içada, `const` não.

## Retomar em outra conta/sessão
Conta nova: GitHub vinculado + conector Supabase (SELECT) + plugin `movh`. Clonar o MovhGen, `git branch -r | grep wip/`, ler a seção 0; se houver `wip/...`, continuar do primeiro `[ ]`. Passos completos: `docs/procedimentos-raros.md` (e seção 15 do CONTEXTO).

## Git
`git fetch`; branch nova a partir do `origin/main`; commit com as linhas de atribuição do system-reminder; PR via `gh api repos/lguilh3rme/REPO/pulls` (GraphQL bloqueado); merge squash por `gh api -X PUT .../merge -f merge_method=squash -f commit_title='[skip netlify] ...'`. `gh pr create` falha (GraphQL): sempre `gh api`. Depois `git checkout -B main origin/main` e apagar a branch local. Aviso do hook de stop "unpushed commit(s)" após squash é falso positivo se `git diff --stat origin/main BRANCH` for vazio: não repushar.

## Sem `gh` (chat do claude.ai)
Sem `$GITHUB_TOKEN` não há push: entregar `index.html` + patch (`git diff`) do MovhGen, `index.html`+`version.json` do app e o zip do plugin, e dizer o que o usuário deve commitar. Se `gh` não existir, usar `curl` com `$GITHUB_TOKEN` (api.github.com liberada): `git push https://x-access-token:$GITHUB_TOKEN@github.com/lguilh3rme/REPO.git BRANCH`; PR: `curl -s -X POST -H "Authorization: Bearer $GITHUB_TOKEN" https://api.github.com/repos/lguilh3rme/REPO/pulls -d '{"title":"...","head":"BRANCH","base":"main"}'`; merge: `PUT .../pulls/N/merge` com `{"merge_method":"squash","commit_title":"[skip netlify] ..."}`. Nunca imprimir nem gravar o token em arquivo/commit. Configurar `git config user.name/user.email` antes do commit.

## Agents (repo MovhGen, `.claude/agents/`)
`movh-treino` (montar/revisar protocolos; conhece a fase única base 8 sem e a progressão dupla; lê `docs/aprendizados-treino.md` e `docs/base-teorica.md`) e `movh-gestao` (vencimentos, cobrança, mensagens). Só leem e sugerem. Dúvida de treino → movh-treino; cobrança/renovação → movh-gestao.

## Bloqueios e passos manuais
- Comando recusado (ex.: plugin de privacidade): parar, avisar e não contornar. Passos manuais só se o dono quiser.
- Causa do bloqueio `cc-plugin-privacy` (17-18/12): e-mail real do dono dentro do código/testes (era `A_PERSONAL_EMAILS` no `app.js`). Agora vive em `tools/config.json` (`personalEmails`) e o export troca `__MOVH_PERSONAL_EMAILS__`. NUNCA colocar e-mail real em `src/`, `tools/*.js` ou testes; scripts que o citem também são barrados (usar Edit, não script com o e-mail).
- Export à mão: criar a pasta antes (`mkdir -p /tmp/x`), senão dá ENOENT. `bash tools/run_all.sh` já cria.

## Testes (da raiz do MovhGen, caminhos ABSOLUTOS)
ATALHO: `bash tools/run_all.sh` roda a suíte inteira (sintaxe, export, 10 testes) e imprime só PASS/FAIL com as contagens esperadas (`-v` mostra detalhe). Publicar o app: `bash tools/release.sh` (ensaio: export, A_BUILD==version.json, cmp com o clone do `movh`; diz IDÊNTICO e não gasta crédito) e `bash tools/release.sh --push -m "texto"` (commit + push direto no main do `movh`; exporte `MOVH_TRAILER` com as linhas de atribuição). Lista detalhada abaixo só para depurar um teste.
Detalhe de cada teste (contagens esperadas, `kbm.py`, `t.py`) só para depurar: `docs/procedimentos-raros.md`.

## No terminal local (Claude Code)
- Usar `git`/`gh` normais com o login do `gh` (não `add_repo`, não `$GITHUB_TOKEN`).
- `kbm.py` usa caminho relativo (`$PWD/index.html`), não `/home/claude/movhgen`.
- ⚠️ Se o Claude Code estiver atrás de proxy (ex.: `fcc-claude`), o modelo pode NÃO ser da Anthropic → NÃO consultar Supabase com dados de aluno nem colar segredos.

## Fechamento da rodada
Resumo curto (o que mudou, PR/merge, testes, o que NÃO foi testado, ação do usuário). Registrar o aprendizado no CONTEXTO.md (PR junto) e na memória.