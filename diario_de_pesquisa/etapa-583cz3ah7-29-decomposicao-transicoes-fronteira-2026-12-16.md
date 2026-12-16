# Etapa 583-CZ.3-AH.7.29 — decomposição das transições na fronteira de proximidade R=1

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — recálculo integral das 44 séries leave-one-class-out, identidade logarítmica exata, cinco testes sintéticos aprovados, CI verde e artefato registrado.

## Pergunta

Quando a exclusão de uma classe faz uma célula entrar ou sair da faixa \(|\log_2R|\le0,10\), a mudança é causada pela marginal global da palavra ou pela massa total global? Há alguma alteração local da classe remanescente?

## Identidade estrutural

Para uma classe remanescente \(c\), a exclusão de outra classe \(q\) não modifica sua contagem conjunta \(n_{wch}\) nem sua massa própria \(n_{ch}\). Portanto:
\[
R_{wch}=\frac{n_{wch}N_h}{n_{wh}n_{ch}},
\qquad
\Delta_q\log_2R_{wch}
=
\log_2\frac{N_h^{(-q)}}{N_h}
-
\log_2\frac{n_{wh}^{(-q)}}{n_{wh}}.
\]

A decomposição tem apenas dois termos globais: **massa total** \(\Delta_N=\log_2(N_h^{(-q)}/N_h)\) e **marginal da palavra** \(\Delta_w=-\log_2(n_{wh}^{(-q)}/n_{wh})\).

Não existe termo local variável para uma classe que permanece no censo: \(n_{wch}\) e \(n_{ch}\) são invariantes sob a exclusão de outra classe. Chamar essa parcela de “efeito local” seria incorreto. A identidade foi verificada em cada transição, com tolerância \(10^{-10}\).

## Censo de transições

Uma transição é uma célula classe–palavra retida que muda entre fora e dentro do limiar. A própria classe excluída não é contabilizada como saída: ela deixa de pertencer ao universo comparável.

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| Células próximas no censo-base | 11 | 4 |
| Eventos de transição nas 22 exclusões | 62 | 24 |
| Entradas na faixa | 28 | 18 |
| Saídas da faixa | 34 | 6 |
| Eventos dominados pela marginal da palavra | 22 | 3 |
| Eventos dominados pela massa total | 40 | 21 |
| Mediana da participação absoluta do termo da palavra | 0,00002394 | 0 |

A dominância compara os módulos dos dois termos. Em caso de cancelamento, a participação absoluta é uma medida de decomposição, não uma fração causal.

### Palavra 11111111

| Indicador | {1,4} | {2,3} |
|---|---:|---:|
| Entradas | 18 | 12 |
| Saídas | 6 | 0 |
| Eventos dominados pela massa total | 18 | 12 |
| Eventos dominados pela marginal da palavra | 6 | 0 |

Assim, a movimentação de 11111111 para dentro da faixa decorre sobretudo da redução de \(N_h\), não de alterações locais ou da marginal da própria palavra. Na holonomia {2,3}, as 12 entradas são inteiramente explicadas pelo termo de massa total.

## Experimento crítico P25 — palavra 01101111, holonomia {1,4}

Ao excluir P25:
- P11 / 01101111 entra na faixa: \(d\) cai de 0,164882 para 0,095641 bits;
- P24 / 01101111 sai da faixa: \(d\) sobe de 0,097137 para 0,166378 bits;
- ambas as células recebem exatamente o mesmo deslocamento \(\Delta\log_2R=+0,069241\) bits, pois a mudança é global para a palavra.

A decomposição é:

| Termo | Valor (bits) |
|---|---:|
| Massa total \(\Delta_N\) | −0,050067 |
| Marginal da palavra \(\Delta_w\) | +0,119308 |
| Variação líquida | +0,069241 |

A marginal global de 01101111 cai para 92,0629% do valor original; o termo positivo da palavra supera o termo negativo da massa total. Seu módulo corresponde a 70,44% da soma dos módulos dos dois termos.

É precisamente essa alteração global que faz a célula de P11 atravessar o limiar, enquanto a célula de P24, que recebe o mesmo deslocamento em log-R, atravessa no sentido contrário. A multiplicidade 35 de P11 amplifica o efeito no ranking ponderado, mas não muda a identidade aritmética.

## Exclusão de P01 — entradas de 11111111

Em {1,4}, retirar P01 faz três classes (P18, P05 e P11) entrarem na faixa para 11111111. Para essa palavra, a marginal \(n_{wh}\) permanece idêntica: P01 não contribui para essa palavra. O deslocamento é exclusivamente:
\[
\Delta\log_2R=\log_2(N_h^{(-P01)}/N_h)=-0,005329.
\]
As três classes estavam pouco além do limiar (distâncias 0,100243; 0,100139; 0,100086 bits).

Em {2,3}, retirar P01 também faz quatro classes (P18, P05, P25 e P11) entrarem para 11111111, com deslocamento exclusivamente de massa total de −0,006796 bits. Isso demonstra que uma palavra pode ganhar células próximas sem que sua própria marginal se altere.

A exclusão de P01 também faz P20 / 00001001 sair da faixa em {1,4}: o termo de massa total é −0,005329 bits, mas o termo da marginal da palavra é +0,204802 bits; este último domina amplamente. A marginal de 00001001 cai para 86,7658% do valor inicial.

## Exclusão de P11 e outras classes

Na holonomia {1,4}, retirar P11 gera oito transições: duas entradas e seis saídas. A entrada de P04 / 00110011 é quase exclusivamente explicada pela massa total (−0,282159 bits); a marginal da palavra praticamente não muda. Já a saída de P25 / 11111111 combina −0,282159 bits de massa total com +0,304722 bits da marginal da palavra, resultando em +0,022563 bits.

Na holonomia {2,3}, retirar P11 produz uma entrada e uma saída, ambas em P04. O deslocamento é inteiramente devido à massa total, pois as marginais das palavras envolvidas não mudam.

Outras exclusões com maior número de transições:
- {1,4}: P13 gera 12 eventos (cinco entradas e sete saídas); P05, P11 e P18 geram oito eventos cada.
- {2,3}: P13 gera cinco eventos; P01 e P17 geram quatro cada.

A variação de \(N_h\) depende da massa da classe retirada. Entretanto, o número de transições também depende de quais palavras a classe retirada altera em \(n_{wh}\), bem como da posição inicial de cada célula em relação ao limiar.

## Conclusão

**Conclusão AH.7.29:** as entradas e saídas da faixa de proximidade são explicadas exatamente por duas marginais globais: massa total e frequência global da palavra. Para cada classe retida, suas contagens locais \(n_{wch}\) e \(n_{ch}\) não mudam. Portanto, a explicação correta não é uma alteração local da classe, mas a resposta de cada classe ao deslocamento global comum em \(\log_2R\) da palavra.

O caso P25 / 01101111 é um exemplo em que a marginal da palavra domina (70,44% da soma dos módulos), produzindo entrada em P11 e saída em P24. Já as entradas de 11111111 após excluir P01 são explicadas apenas pela redução da massa total. Na holonomia {2,3}, todas as entradas da palavra-alvo decorrem desse mesmo termo.

O resultado é uma identidade aritmética e um censo descritivo finito. Não implica causalidade estatística, significância, invariância por isotopia ou universalidade.

## Implementação e homologação

- Script: scripts/analyze_stage583cz3ah7_29_boundary_transition_decomposition.py.
- Testes: scripts/tests/test_stage583cz3ah7_29_boundary_transition_decomposition.py — cinco controles sintéticos aprovados.
- Workflow: .github/workflows/verify-stage583cz3ah7-29.yml.
- CI: [49921200298 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49921200298).
- Artefato: 17054529642, borromean-stage583cz3ah7-29-boundary-transition-decomposition.
- SHA-256 ZIP: 185396b9de71f48f7de4b23c187820917210fe304ce823896509cf6736d0d0a0.
- SHA-256 JSON: 71f3657c49325e1f30d09a564e9f6bba4563bdd70f6009dc4710eed6f303fb01.
