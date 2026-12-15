# Etapa 322 — Auditoria das longitudes candidatas como comutadores — 15/12/2026

## Objetivo

Testar as palavras periféricas candidatas extraídas da cúspide computacional contra as seis relações de Wirtinger do diagrama de Meilhan. A auditoria deve distinguir igualdade no grupo livre, igualdade no grupo apresentado e identificação geométrica com a longitude preferida.

## Resultado algébrico

O verificador `scripts/borromean_stage322_longitude_commutator_audit.py` confirmou, por redução livre exata, as três expressões:

[
\begin{aligned}
\lambda_1^{\mathrm{cand}}&=m_2m_3^{-1}m_2^{-1}m_3=[m_2,m_3^{-1}],\\
\lambda_2^{\mathrm{cand}}&=m_3m_1^{-1}m_3^{-1}m_1=[m_3,m_1^{-1}],\\
\lambda_3^{\mathrm{cand}}&=m_1m_2^{-1}m_1^{-1}m_2=[m_1,m_2^{-1}],
\end{aligned}
]

com a convenção ([x,y]=xyx^{-1}y^{-1}).

As três palavras têm soma de expoentes zero. As relações de retorno da apresentação de Wirtinger implicam que cada candidata comuta com seu meridiano correspondente no grupo apresentado. A CI [49481916359](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49481916359) executou o verificador com sucesso.

Certificado: `certificados/borromean_stage322_longitude_commutator_audit.json`.

## Correção de orientação identificada na comparação

A comparação direta com as palavras de longitude preferida de Meilhan, registradas na Etapa 185, revela um detalhe essencial: as candidatas acima não coincidem com as palavras preferidas na orientação publicada; cada uma é exatamente a inversa da correspondente longitude de Meilhan.

Por exemplo:

[
\lambda_1^{\mathrm{Meilhan}}=m_3^{-1}m_2m_3m_2^{-1},
\qquad
\lambda_1^{\mathrm{cand}}=m_2m_3^{-1}m_2^{-1}m_3
=(\lambda_1^{\mathrm{Meilhan}})^{-1}.
]

O mesmo vale ciclicamente para as componentes 2 e 3. A inversão preserva a condição de soma de expoentes zero. Portanto, o cálculo é compatível com a longitude preferida até orientação, mas ainda não transportamos uma orientação de componente da triangulação semissimplicial para o diagrama de Meilhan.

## Conclusões e limites

- **Verificado:** as palavras periféricas candidatas são comutadores explícitos e têm abelianização zero.
- **Verificado:** no grupo de Wirtinger, cada candidata comuta com o meridiano correspondente pelas relações de retorno.
- **Verificado por comparação formal:** cada candidata é a inversa da longitude preferida correspondente no sistema de Meilhan.
- **Não estabelecido:** qual componente de Meilhan corresponde à cúspide *knot-strand*.
- **Não estabelecido:** se a orientação da curva periférica semissimplicial coincide ou é oposta à orientação da componente de Meilhan após um mapa ambiente marcado.
- **Não estabelecido:** um isomorfismo marcado entre as apresentações completas.

A distinção de orientação não é cosmética: ela precisa ser registrada antes de chamar uma palavra de longitude preferida com orientação específica.

## Próxima etapa

Etapa 323: verificar computacionalmente as três inversões no grupo livre e registrar a comparação com a fonte. Em seguida, investigar a possibilidade de obter uma identificação marcada usando dados orientados da triangulação e do diagrama, sem escolher uma componente por simetria.
