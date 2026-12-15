# Etapa 321 — Compatibilidade periférica entre Wirtinger e \(S_3\) — 15/12/2026

## Objetivo

Testar se as imagens periféricas calculadas na Etapa 320 podem ocorrer numa representação do grupo de Wirtinger transcrito para o diagrama de Meilhan. A meta é uma auditoria de compatibilidade finita, não construir uma identificação marcada entre os grupos fundamentais.

## Dados algébricos

A apresentação de incidência contém as seis relações:

[
\begin{aligned}
n_1&=m_3m_1m_3^{-1}, & n_2&=m_1m_2m_1^{-1}, & n_3&=m_2m_3m_2^{-1},\\
m_2&=n_1^{-1}n_2n_1, & m_3&=n_2^{-1}n_3n_2, & m_1&=n_3^{-1}n_1n_3.
\end{aligned}
]

As palavras periféricas candidatas obtidas das duas passagens por baixo de cada componente são:

[
\lambda_1^{\rm cand}=n_3^{-1}m_3,\qquad
\lambda_2^{\rm cand}=n_1^{-1}m_1,\qquad
\lambda_3^{\rm cand}=n_2^{-1}m_2.
]

Cada uma centraliza o meridiano correspondente como consequência das relações. A identificação dessas palavras com as longitudes preferidas ainda exige auditoria de enquadramento e convenção de orientação.

## Busca exaustiva em \(S_3\)

O script `scripts/borromean_stage321_wirtinger_S3_peripheral_compatibility.py` percorre as 216 atribuições possíveis de \((m_1,m_2,m_3)\in S_3^3\), deriva \(n_1,n_2,n_3\) pelas três primeiras relações e testa as três relações de retorno.

A CI [49481682922](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49481682922) concluiu com sucesso e registrou:

- 216 atribuições examinadas;
- 138 representações que satisfazem as seis relações;
- para cada componente \(i=1,2,3\), exatamente 6 representações em que a imagem de \(m_i\) coincide com \(\rho(\mu_s)=(1,2,0)\) e a longitude candidata coincide com \(\rho(\lambda_s)=(2,0,1)\);
- todas as 18 representações correspondentes (6 por componente) são sobrejetivas em \(S_3\);
- as imagens de cada longitude candidata comutam com a imagem do meridiano correspondente.

Certificado: `certificados/borromean_stage321_wirtinger_S3_compatibility.json`.

## Conclusão

Há compatibilidade não acidental no nível do quociente \(S_3\): para cada uma das três possíveis etiquetas de componente, existem representações sobrejetivas do grupo de Wirtinger cujas imagens meridiana e longitudinal candidata coincidem exatamente com as imagens da cúspide semissimplicial.

Isso **não identifica** a cúspide com \(m_1\), \(m_2\) ou \(m_3\). A simetria cíclica \(C_3\) dos dados do diagrama deixa as três opções indistinguíveis. Também não prova que os grupos fundamentais completos sejam isomorfos por um mapa que preserve periferia: dois homomorfismos para o mesmo grupo finito podem coincidir na periferia sem vir de um mapa entre os grupos de origem.

## Limites

1. A palavra longitudinal é candidata; a normalização como longitude preferida ainda precisa ser demonstrada.
2. Não foi construído um whisker ambiente entre os pontos-base das duas apresentações.
3. A compatibilidade em \(S_3\) é necessária como teste de consistência, mas não suficiente para uma equivalência marcada.
4. Não se atribui índice de componente à cúspide *knot-strand*.

## Próximo passo

Etapa 322: auditar a palavra longitudinal candidata contra o enquadramento zero e as convenções de orientação do diagrama; em paralelo, investigar um mapa marcado de apresentações ou um conjunto de invariantes periféricos mais forte que possa separar as três possíveis identificações.
