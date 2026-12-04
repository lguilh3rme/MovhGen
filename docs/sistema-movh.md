# Sistema MOVH: motor único de progressão (03/12/2026)
Consolida o que já existia (escada por padrão, progressão dupla, marcos 4/8/12, deload reativo, ciclos de 12 semanas) com o que se definiu para as coletivas (docs/coletivas-estrutura.md) e para o personal. Uma lógica, três módulos, cada um com seus parâmetros. Documento vivo: lapidar a cada rodada.

## 1. Motor comum (vale para todos)
- **Escada = o QUE sobe; alavanca = COMO sobe.** Escada: 13 padrões × N1-N4 (docs/escada-padroes.md). Alavancas, nesta ordem de preferência: reps → densidade (descanso ou transição) → carga → complexidade (degrau da escada) → volume. Uma alavanca por vez; âncoras ficam para comparar.
- **Três escalas:** micro (semana a semana), meso (bloco de ~4 semanas, troca de variante ou valência), macro (ciclo de 12 semanas = Base · Construção · Consolidação, com teste na S12; depois Ciclo 2 sem voltar à Base). Marcos nas semanas 4, 8 e 12. Temporada = ciclos em sequência com rodízio de ênfase e 1 habilidade nova por ciclo.
- **Gatilhos de decisão:** progressão dupla (topo da faixa em todas as séries com RIR ≥2 → sobe); alívio reativo (placar ou carga cai >10% em 2 sessões, ou dor/fadiga repetida → semana seguinte alivia ~30%; sem sinal, não corta); degrau da escada só na virada de meso; mudança num meso vale para os próximos, nunca para os anteriores (`mesoEspelhar`).
- **Regras de desenho:** sem dois movimentos do mesmo padrão na mesma sessão (salvo foco intencional); composto pesado descansa 2'; ênfase segue o objetivo (inferiores na turma de alunas; pouco peito no foco pernas/glúteo/ombro postural); movimento técnico repete por um bloco inteiro; toda sessão tem regressão (N1) e progressão (N3).
- **Linguagem do aluno:** Base · Construção · Consolidação, etapa e marco; nunca sigla.
- **Sinal:** cada módulo alimenta o motor com um dado diferente (abaixo). Sem sinal, o motor mantém.

## 2. O que cada módulo tem de próprio
| | Coletivas | Consultoria online (protocolo) | Personal presencial |
|---|---|---|---|
| Quem conduz | Professor, turma aberta (3-10) | Aluno sozinho, professor ajusta | Professor presente, 1 ou 2 alunos |
| Unidade | Aula (2 por dia) | Sessão do protocolo | Aula do pacote (8 ou 12) |
| Sinal | Placar da turma (tempo, round em que as reps caíram) | Carga (e RPE) registrada no app | Carga e percepção registradas na aula |
| Alavanca dominante | Densidade e formato (CS, EST, WOD, bisets) | Reps → carga (progressão dupla) | Carga e técnica, por aula |
| Âncoras | ~60% das estações, fixas no bloco | Exercícios-âncora entre fases | Padrões da adaptação, depois split base |
| Escada | N1/N3 como regressão e progressão na mesma aula | Troca de degrau na Próxima fase | Degrau sobe mais rápido (técnica assistida) |
| Porta de entrada | S1 de cada bloco; toda estação tem N1 | Adaptação 4 sem (iniciante/retorno) ou Base com folga | Adaptação de 4 aulas |
| Ciclo | 12 semanas + temporada | 12 semanas + Ciclo 2 | 4 aulas de adaptação → protocolo base de 8 sem |
| Flexibilidade | Troca por dia, mesmo formato nunca em dias seguidos | Rascunho "v2" no Quadro, ativação agendada | Programa por data, pacote 30 dias (+7) |
| Onde vive | `aulas_coletivas.dados` | `protocolos`, app do aluno | `treinos_personal`, `personal_registros` |

## 3. Estado no Gerador (conferido até v70.5)
- **Pronto:** progressão dupla e fase única de 8 semanas; deload reativo e ativação agendada (v68.4); Próxima fase com troca pela escada (v68.2); volume por músculo (v68.6); `mesoEspelhar` (v68.7); carga padrão por sexo (v70.0, app só no GitHub); controle de pacote e aulas do personal e lista de alunos (v70.3 a v70.5); estrutura de coletivas em ciclos (docs; semana 1 no banco).
- **A conferir:** se N1-N4 estão em campo no banco (a proposta de 17/11 dizia que não havia).
- **Falta:** registro de reps no app (hoje só carga); placar das coletivas guardado no sistema (hoje só no texto); ciclo, semana e alavanca como dado visível; protocolo vinculado ao personal; rampa de volume da Base para iniciante; deploy do app (Netlify sem crédito).

## 4. Backlog por ganho de precisão e eficiência
1. **Semana X de 12 · alavanca da semana** como cartão no Início e no Personal/Coletivas (só Gerador, sem deploy).
2. **Placar das coletivas** guardado em cada bloco (tempo, round em que as reps caíram), com comparação ao benchmark (só Gerador, sem DDL).
3. **Registro de reps no app** (consultoria): fecha a progressão dupla. Exige deploy do app.
4. **Protocolo vinculado ao personal** (proposta quando não há aula; o treino realizado substitui o do dia). Gerador + app.
5. **Rampa de volume da Base** para iniciante.
6. **Revisão a cada ciclo** dos parâmetros contra os placares e registros reais (aprendizado entra em docs/aprendizados-treino.md).
