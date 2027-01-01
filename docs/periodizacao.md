# Periodização e variáveis: regra única (01/01/2027)
Complementa docs/sistema-movh.md (motor comum). [código] = já implementado; [regra] = combinado a aplicar à mão; [proposta] = falta o OK do dono.

| Módulo | Ciclo | Alavancas | Intensidade | Alívio |
|---|---|---|---|---|
| Força individual | 12 sem (8+4) | reps → carga (dupla progressão) [código] | RIR 2 (última 1) | reativo |
| Coletivas | 12 sem (3×4) | densidade, formato | RPE 8-9 no metabólico; RIR 2 no tensional | reativo |
| Corrida | 12 sem | tempo/tiros: +8%/sem em 3 sem + 1 de assentamento, teto +30% [código] | ~80% fácil; zonas pelo teste de 3 km | sem 4, 8, 12 |
| Híbrido | 12 sem | voltas → distância/reps → carga [proposta: 3→4→5 voltas, sobe só com RPE ≤8] | RPE 7-8 | sem 4, 8, 12 |

## Corrida
- [regra] Novo ciclo nunca parte abaixo do tempo-base anterior; só cai com dor, pausa ou aderência baixa. Partir do base (não do pico); subir ~10% só com registro de que cumpriu.
- [regra] Iniciante: caminhada-corrida. Intermediário: contínuo + 1 qualidade. Avançado: até 2 qualidades, longe da perna pesada.
- [regra] Intervalado de VO2: tiros de 2-5 min. Reteste de 3 km na sem 1 de cada ciclo.
- [regra] Não escrever minutos no texto livre: o app calcula e o texto passa a contradizer.
- Lacunas: sem registro do realizado no app; sem objetivo de prova (data, polimento); híbrido sem progressão automática; passagem de ciclo não olha o pico anterior.

## Por objetivo (é isto que manda; o mínimo de saúde não é meta)
Status: [F] = número vem de fonte com resumo lido; [M] = decisão/prática MOVH, ajustável; [?] = de memória, conferir antes de citar.

| Objetivo | Força: séries/músculo/sem | Reps · carga | RIR · descanso | Condicionamento/sem |
|---|---|---|---|---|
| Saúde (mínimo) | ≥2 dias, todos os grupos [F OMS] | 8-15 [M] | 2-4 · 1-2' [M] | 150-300' moderado ou 75-150' vigoroso [F OMS] |
| Iniciante / retorno (4 sem) | 4-9 [M] | 10-15 · leve [M] | 3-4 · conforme precisar [M] | 60-150' fácil, subindo [M] |
| Hipertrofia | 10-20 (quadríceps 12-24) [F Schoenfeld/Pelland + M]; indireta = 0,5 [F Pelland] | 6-15 [M] | 1-3 · compostos 2', isolados ≥1' [F Robinson/Singer] | 2-3x leve, sem atrapalhar perna [M] |
| Força | 2-3+ séries por exercício [F ACSM] | 3-6 · ≈80% 1RM+ [F ACSM] | 1-3 · 2-5' [M] | pouco volume de corrida [F Wilson] |
| Potência | 3-5 séries [M] | 3-6 · 30-70% 1RM, subida rápida [F ACSM] | 3+ · 2-3' [M] | à parte [M] |
| Emagrecimento / definição | manter 10+ [M] | 6-15 [M] | 1-3 · 1-2' [M] | 150' e subir até 250'+ [? ACSM 2009]; déficit é com nutricionista |
| Corrida 5/10 km | 2x, pesada, pouca série [M] | 4-8 [M] | 2-3 · 2-3' [M] | 3-4x, ~80% fácil [F Stöggl] |
| Híbrido | 8-14 [M] | 5-12 [M] | 1-3 · 2' [M] | 2-3x; separar da perna pesada [F Huiberts] |
| 60+ | 2-3x/sem, progressivo, incluir potência [? NSCA 2019] | 8-15 → 70-85% [?] | 2-3 · 2' [M] | igual OMS + equilíbrio [?] |

Comum: cada grupo ≥2x/sem [F ACSM]; falha não é obrigatória [F ACSM]; periodização complexa não mostrou ganho consistente no adulto médio [F ACSM], então o simples bem registrado vale mais.

## Variáveis: ordem de ajuste e sinal
1. Aderência < meta → simplificar (menos dias/tempo), não progredir.
2. Dor → trocar exercício/amplitude, reduzir o que irrita, encaminhar.
3. Progrediu → manter. Não mexer no que funciona.
4. Parou 2-3 sem, sono e esforço ok → +1-2 séries no músculo-alvo (até o teto) ou trocar a variante.
5. Parou e esforço/fadiga altos → alívio (~30% menos séries), depois retomar.

## Polimento antes de prova
≤21 dias, volume -41 a 60% progressivo, mantendo intensidade e frequência [F Wang 2023, PMID 37163550].

## Lacunas no sistema (não implementado)
- O Gerador usa 10-20 para todos os objetivos; as faixas por objetivo valem na revisão manual e no movh-treino. [proposta] campo "objetivo" no protocolo para a Análise técnica escolher a faixa.
- Sem registro de corrida feita nem de reps no app.
- Conferir: Donnelly 2009 (página bloqueada) e os valores NSCA 2019 (só o resumo, sem números).

## Fontes
- OMS 2020 (Bull et al.): https://pmc.ncbi.nlm.nih.gov/articles/7719906/
- ACSM 2026 (resumo oficial): https://acsm.org/resistance-training-guidelines-update-2026/
- Polimento: https://pubmed.ncbi.nlm.nih.gov/37163550/
- Demais (Pelland, Schoenfeld, Robinson, Singer, Huiberts, Wilson, Stöggl): docs/base-teorica.md. Magic Training: sem acesso.
