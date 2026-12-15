# Etapa 325 — Produto cup da base periférica integral — 15/12/2026

## Objetivo

Calcular o emparelhamento cohomológico integral da base periférica \((\mu_s,\lambda_s)\) do toro da cúspide *knot-strand*. O cálculo fornece uma auditoria independente da unimodularidade da base e fixa o sinal do produto cup relativamente à orientação combinatória escolhida para a superfície.

## Método

A cúspide é uma superfície triangulada com 12 vértices, 36 arestas e 24 triângulos. Usamos os cociclos integrais \(u_\mu,u_\lambda\) já construídos a partir dos dados das arestas. A matriz de períodos sobre os ciclos periféricos é

[
\begin{pmatrix}
\langle u_\mu,\mu_s\rangle & \langle u_\mu,\lambda_s\rangle\\
\langle u_\lambda,\mu_s\rangle & \langle u_\lambda,\lambda_s\rangle
\end{pmatrix}
=
\begin{pmatrix}1&0\\0&1\end{pmatrix}.
]

Para o produto cup, usamos a diagonal de Alexander–Whitney com uma ordenação global dos vértices. Essa ordenação é importante: o complexo de cúspide é um \(\Delta\)-complexo com arestas paralelas, e as ordenações locais dos cantos não são globalmente compatíveis. O verificador identifica as arestas dentro de cada triângulo, sem colapsar arestas distintas que tenham os mesmos extremos.

## Resultado

O script `scripts/borromean_stage325_peripheral_cup_pairing.py` calcula:

[
\boxed{
\left(\langle u_i\smile u_j,[T]\rangle\right)_{i,j\in\{\mu,\lambda\}}
=
\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
}
]

Foram verificados:
- os dois produtos cup diagonais são zero;
- o emparelhamento é antissimétrico;
- o valor absoluto do emparelhamento fundamental é 1;
- a matriz de períodos dos ciclos e cociclos é a identidade.

A CI [49483141934](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49483141934) concluiu com sucesso.

Certificado: `certificados/borromean_stage325_peripheral_cup_pairing.json`.

## Interpretação

Os ciclos \(\mu_s,\lambda_s\) e os cociclos duais formam uma base simplética unimodular para a homologia e cohomologia do toro da cúspide. O sinal \(+1\) do produto \(u_\mu\smile u_\lambda\) é relativo à orientação combinatória coerente escolhida na Etapa 299.

Esse resultado confirma a estrutura interna da periferia. Ele não compara ainda essa orientação com a orientação ambiente e a convenção de meridiano positivo do diagrama de Meilhan. Portanto, não resolve a inversão longitudinal da Etapa 323 nem identifica a cúspide com uma componente nomeada.

## Limites

1. A orientação global da superfície é coerente, mas seu sinal não foi transportado por um mapa marcado para a orientação ambiente do diagrama.
2. O cálculo é em cohomologia da superfície, não em palavras baseadas de \(\pi_1\).
3. Não há identificação de componente \(m_1,m_2,m_3\).
4. Não se infere uma longitude preferida marcada apenas do emparelhamento cup.

## Próxima etapa

Etapa 326: verificar se a triangulação de oito tetraedros contém uma orientação ambiente explícita e coerente, e se a orientação induzida no toro da cúspide pode ser relacionada sem ambiguidade à orientação combinatória usada aqui. Se a estrutura disponível não determinar essa orientação, registrar a liberdade global de sinal e seu efeito sobre a comparação com Meilhan.
