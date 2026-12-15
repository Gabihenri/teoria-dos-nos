# Etapa 330 — Três marcações periféricas cíclicas — 15/12/2026

## Objetivo

Transportar o isomorfismo de Nielsen da Etapa 329 pela simetria cíclica do diagrama de Borromean e verificar as três possíveis etiquetas de componente, sem selecionar uma delas artificialmente.

## Resultado

A CI [49485736915](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49485736915) verificou três aplicações livres, com inversas explícitas, todas preservando a estrutura dos relatores e a marcação periférica.

As três transformações são:

[
\begin{array}{c|ccc}
&g_{68}&g_{665}&g_{668}\\\hline
\phi_1&m_1m_2^{-1}&m_1&m_3^{-1}\\
\phi_2&m_2m_3^{-1}&m_2&m_1^{-1}\\
\phi_3&m_3m_1^{-1}&m_3&m_2^{-1}
\end{array}
]

Para cada \(i=1,2,3\), a periferia é enviada a:

[
\boxed{
\mu_s\longmapsto m_i,
\qquad
\lambda_s\longmapsto\lambda_i^{-1}.
}
]

Os três mapas satisfazem:
- as duas relações semissimpliciais são enviadas a conjugados/inversos de duas relações de Wirtinger;
- a terceira relação de Wirtinger é redundante pela identidade explícita da Etapa 329, transportada ciclicamente;
- as aplicações de grupos livres têm inversas explícitas;
- o sinal longitudinal é o compatível com a orientação de fronteira da Etapa 327.

Certificado: `certificados/borromean_stage330_cyclic_peripheral_markings.json`.
Verificador: `scripts/borromean_stage330_cyclic_peripheral_markings.py`.

## Interpretação

A identificação algébrica periférica pode ser feita com qualquer uma das três componentes, por meio de três marcações relacionadas pela simetria cíclica \(C_3\). Portanto, a escolha de \(m_1\) na Etapa 329 não era uma conclusão geométrica privilegiada; era uma escolha de marcação entre três equivalentes.

O resultado resolve a ambiguidade algébrica: existem três isomorfismos periféricos explícitos, um para cada componente. Não resolve a ambiguidade geométrica do modelo sem marcação, pois não há dado intrínseco que selecione um dos três.

## Limites

1. As três aplicações são isomorfismos algébricos de apresentações; não são homeomorfismos ambientes construídos.
2. Não foi fornecido um caminho geométrico entre o ponto-base da triangulação e o ponto-base do diagrama.
3. A simetria \(C_3\) não é quebrada; nenhuma componente é intrinsecamente distinguida.
4. A identificação da periferia é explícita no nível de \(\pi_1\), mas a realização geométrica do mapa ainda está aberta.

## Próxima etapa

Etapa 331: investigar se a isomorfia algébrica e a marcação periférica podem ser realizadas por uma aplicação geométrica entre as triangulações, usando uma triangulação comum, uma sequência de movimentos de Pachner ou uma identificação explícita das cúspides. Separar cuidadosamente a existência algébrica já provada da construção geométrica ainda não realizada.
