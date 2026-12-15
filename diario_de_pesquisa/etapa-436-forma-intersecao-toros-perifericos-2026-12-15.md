# Etapa 436 — forma de interseção integral nos toros periféricos — 15/12/2026

## Objetivo

Calcular a forma alternada de interseção nas bases meridiano–núcleo longitudinal certificadas na Etapa 434, usando as orientações combinatórias da Etapa 435.

## Método

Em cada toro, construímos cociclos integrais de grau 1 \(\alpha,\beta\), impondo:
\[
\delta\alpha=\delta\beta=0,
\]
\[
(\langle\alpha,m\rangle,\langle\alpha,\ell\rangle)=(1,0),\qquad
(\langle\beta,m\rangle,\langle\beta,\ell\rangle)=(0,1).
\]
A avaliação do produto cup de Alexander–Whitney num triângulo ordenado \([v<e<f]\) é
\[
(\alpha\smile\beta)([v,e,f])=\alpha([v,e])\,\beta([e,f]).
\]
Somamos essas avaliações com os coeficientes do ciclo fundamental orientado Stage 435. A antissimetria em grau 1 é verificada comparando \(\langle\alpha\smile\beta,[T]\rangle\) e \(\langle\beta\smile\alpha,[T]\rangle\).

## Critérios

- Os cociclos são integrais e fechados.
- As normalizações nas classes meridiana e longitudinal são a identidade.
- As avaliações cup são opostas.
- O valor absoluto da avaliação cruzada é 1, isto é, o emparelhamento é unimodular.

## Convenção e limite

A forma obtida usa a orientação interna determinística escolhida na Etapa 435 e a convenção Alexander–Whitney/Poincaré dualidade declarada no certificado. Não é ainda a orientação ambiente do núcleo nem a orientação independente do diagrama do enlace. O sinal pode inverter ao trocar a orientação da superfície. O cálculo também não identifica palavras periféricas não abelianas baseadas.

**Status:** aguardando execução do verificador.


## Execução verificada

- GitHub Actions run [49530700704](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49530700704), job `verify-stage436`: **success**.
- Em todos os componentes, os cociclos duais normalizados foram integrais e fechados; a antissimetria do produto cup foi confirmada; o valor absoluto da avaliação cruzada foi 1.
- Matrizes na ordem (meridiano, núcleo longitudinal), com a orientação interna Stage 435:
  - Componente 1 ↔ (m_2): (egin{pmatrix}0&-1\\1&0\end{pmatrix}).
  - Componente 2 ↔ (m_1): (egin{pmatrix}0&1\\-1&0\end{pmatrix}).
  - Componente 3 ↔ (m_3): (egin{pmatrix}0&-1\\1&0\end{pmatrix}).

**Conclusão verificada:** os três emparelhamentos são alternados e unimodulares, como esperado para bases integrais de toros. Os sinais acima são relativos à orientação combinatória escolhida na Etapa 435 e à convenção Alexander–Whitney declarada. Ainda não representam uma orientação ambiente normalizada nem determinam a palavra periférica não abeliana.
