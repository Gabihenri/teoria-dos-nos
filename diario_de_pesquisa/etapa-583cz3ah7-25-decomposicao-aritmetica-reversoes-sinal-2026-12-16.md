# Etapa 583-CZ.3-AH.7.25 — decomposição aritmética das reversões de sinal

**Data:** 16/12/2026  
**Estado:** HOMOLOGADA — recomputação a partir do censo AH.7.1, quatro reversões reconciliadas com AH.7.24, quatro testes sintéticos aprovados e CI concluída com sucesso.

## Questão e identidade matemática

A AH.7.24 localizou quatro reversões de sinal em três componentes singleton. Esta etapa identifica quais fatores aritméticos deslocam cada contribuição entre as duas holonomias.

Para \(n_{wch}>0\):
\[
k(w,c,h)=\frac{n_{wch}}{N_h}\log_2 R_{wch},\qquad
R_{wch}=\frac{n_{wch}N_h}{n_{wh}n_{ch}}.
\]
Como \(n_{wch}/N_h>0\), o sinal de \(k\) é exatamente o sinal de \(\log_2 R\).

A identidade também admite interpretação probabilística:
\[
R_{wch}=\frac{P(C=c\mid W=w,H=h)}{P(C=c\mid H=h)}.
\]
Logo, a contribuição é positiva quando o componente está sobre-representado naquela palavra D8 em relação à sua frequência global na holonomia; é negativa quando está sub-representado. A reversão de sinal é, portanto, um cruzamento do limiar de enriquecimento \(R=1\).

A variação entre holonomias foi fatorada exatamente:
\[
\Delta\log_2 R=
\log_2\frac{n_{14}}{n_{23}}+
\log_2\frac{N_{14}}{N_{23}}-
\log_2\frac{n_{w,14}}{n_{w,23}}-
\log_2\frac{n_{c,14}}{n_{c,23}}.
\]
Os quatro termos representam, respectivamente, frequência conjunta, massa total, marginal da palavra e marginal do componente.

## Fontes e integridade

- AH.7.1: JSON SHA-256 \`42c2024236ad3cf23773eac8d326664026f7dfe71e6a3885c561a253748d9a87\`.
- 583-AB: JSON SHA-256 \`52a3325da87e0431f07e3372aa9674aa12b0012f007a7774d4cccd61d24cbeb1\`.
- AH.7.16: JSON SHA-256 \`b219e7d95db048f49ccf0e33838918126999a160c6de1b6b3435182238850206\`.
- AH.7.17: JSON SHA-256 \`68f84e025d509e949ad634f284c957a9df1582a618883943cc26c7fe37a3801c\`.
- AH.7.20: JSON SHA-256 \`22458ed3535cfdacafb4f2dabbe6a54809a35896dd2c1eafd55b56cb95a36cd8\`.
- AH.7.24: JSON SHA-256 \`91c003ad665e701a807944cc6d5187df62f2e82d3eb59d6635424b7268530ed4\`.

A partição de componentes foi reconstruída por \`prepare_classes\`, com 20.909 componentes \(C8>0\). Os índices D8 vieram da ordem canônica AH.7.20. Cada uma das quatro contribuições calculadas foi reconciliada com os valores assinados publicados na AH.7.24, com tolerância \(10^{-12}\) bits.

## Resultados

As massas totais por holonomia são:
- \(N_{\{1,4\}}=393.224.484.964\);
- \(N_{\{2,3\}}=236.518.870.308\).

O fator global \(\log_2(N_{14}/N_{23})\) é **+0,7333978655 bits**, comum aos quatro eventos.

| Raiz / classe | Palavra D8 | \(R_{\{1,4\}}\) | \(R_{\{2,3\}}\) | Sinal |
|---|---|---:|---:|---|
| 545423 / P04 | 00101101 | 0,6678113 | 1,4798798 | −→+ |
| 545423 / P04 | 01101111 | 0,8541637 | 1,1415254 | −→+ |
| 82674 / P13 | 00010111 | 2,9822881 | 0,6821452 | +→− |
| 332438 / P20 | 00001001 | 0,9928067 | 1,0866670 | −→+ |

Todos os quatro quocientes atravessam a unidade. P20 é o caso mais próximo do limiar na holonomia \(\{1,4\}\): \(R=0,9928067\), apenas cerca de 0,72% abaixo de 1.

### Decomposição de \(\Delta\log_2 R\)

Valores em bits, calculados como \(H=\{1,4\}\) menos \(H=\{2,3\}\).

| Componente / palavra | Conjunta | Massa total | Marginal palavra | Marginal componente | Variação total |
|---|---:|---:|---:|---:|---:|
| P04 / 00101101 | +1,839195 | +0,733398 | −2,984926 | −0,735635 | **−1,147968** |
| P04 / 01101111 | +1,359805 | +0,733398 | −1,775946 | −0,735635 | **−0,418379** |
| P13 / 00010111 | +2,963474 | +0,733398 | −0,813832 | −0,754771 | **+2,128269** |
| P20 / 00001001 | +2,011413 | +0,733398 | −2,145085 | −0,730051 | **−0,130325** |

A soma dos quatro fatores coincide com a diferença direta entre os logaritmos dos quocientes, com erro numérico inferior a \(10^{-12}\) bits em todos os eventos.

## Interpretação

1. **A marginal da palavra é o principal fator negativo nas quatro reversões.** O seu efeito é especialmente forte em P04 e P20.
2. **A frequência conjunta favorece a holonomia \(\{1,4\}\) nos quatro eventos.** Esse efeito, sozinho, não determina o sinal.
3. **Massa total e marginal do componente quase se compensam.** O efeito positivo global de +0,7334 bits é contrabalançado por efeitos de aproximadamente −0,73 a −0,75 bits na marginal do componente.
4. **P13 é a exceção direcional.** O aumento relativo da frequência conjunta (+2,9635 bits) supera os dois efeitos marginais negativos e desloca \(R\) de 2,9823 para 0,6821, produzindo \(+\to-\).
5. **P20 é uma reversão limítrofe.** Seu quociente em \(\{1,4\}\) está muito próximo de 1; ainda assim, a classificação é estável diante da tolerância de sinal aplicada às contribuições, pois o termo não é zero.

A leitura mais compacta é que as reversões não são explicadas por uma simples mudança de frequência conjunta: elas resultam da mudança da razão entre a frequência do componente condicionada à palavra e a frequência global do componente na holonomia. O marginal da palavra é o fator negativo dominante; a frequência conjunta atua em sentido oposto.

## Implementação e homologação

- Script: \`scripts/analyze_stage583cz3ah7_25_reversal_arithmetic.py\`.
- Testes: \`scripts/tests/test_stage583cz3ah7_25_reversal_arithmetic.py\` — quatro controles sintéticos aprovados.
- Workflow: \`.github/workflows/verify-stage583cz3ah7-25.yml\`.
- CI: [49918384796 — sucesso](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49918384796).
- Artefato: 17053313302, \`borromean-stage583cz3ah7-25-reversal-arithmetic\`.
- SHA-256 ZIP: \`195159b6b2def3d31c7bb18bbe9230e0971f6200ae3e8437d0d51c46ece7c8ad\`.
- SHA-256 JSON: \`733160e6143afc071f5a3a9f36d6945543d869afc7a4ca69f828ee3759eb70ee\`.

## Conclusão e limites

**Conclusão AH.7.25:** as quatro reversões são cruzamentos do limiar \(R=1\), isto é, mudanças na sobre-representação relativa do componente em uma palavra D8. O marginal da palavra é o principal fator negativo nos quatro casos, enquanto a frequência conjunta se move no sentido positivo. Em P13, o fator conjunto domina e inverte a direção líquida; em P04 e P20, os efeitos marginais prevalecem.

Trata-se de identidade e decomposição aritmética exatas para as quatro células selecionadas de um censo finito. Não identifica mecanismo causal, interpretação topológica intrínseca, significância estatística ou universalidade.
