# Etapa 212 — Fatoração dos relatores de Wirtinger e comparação no graduado — 15/12/2026

## Objetivo
Conectar a apresentação de três meridianos da Etapa 186 à apresentação mild de dois relatores citada por Suciu–Wang, Exemplo 7.7. Esta etapa estabelece identidades exatas de palavras e compara os termos iniciais de Magnus. Não afirma ainda uma transformação de Tietze completa entre as duas apresentações de grupos.

## 1. Fatoração exata
Com o comutador de grupo [a,b]=aba^{-1}b^{-1}, os relatores da Etapa 186 são exatamente
\[
R_2=[[m_3,m_1^{-1}],m_2],\quad
R_3=[[m_1,m_2^{-1}],m_3],\quad
R_1=[[m_2,m_3^{-1}],m_1].
\]
Por exemplo, a primeira expressão se expande literalmente em
\[
m_3m_1^{-1}m_3^{-1}m_1m_2m_1^{-1}m_3m_1m_3^{-1}m_2^{-1},
\]
que é R₂ na apresentação reduzida. As outras duas identidades também são identidades no grupo livre.

## 2. Termos iniciais de Magnus
Identificamos x=X₂, y=X₁, z=X₃. A expansão até grau três dá
\[
\operatorname{in}(R_2)=-[x,[y,z]],\quad
\operatorname{in}(R_3)=[z,[y,x]],\quad
\operatorname{in}(R_1)=[x,[y,z]]-[z,[y,x]].
\]
Definindo r₁=[x,[y,z]] e r₂=[z,[y,x]], os três termos iniciais são −r₁, r₂ e r₁−r₂. Consequentemente, o ideal de Lie integral gerado pelos três é exatamente (r₁,r₂). A mudança de geradores é unimodular sobre Z.

## 3. Relação com Suciu–Wang
Suciu e Wang, *Cup products, lower central series, and holonomy Lie algebras*, Exemplo 7.7, registram para o grupo dos Borromeanos uma apresentação com três geradores e dois relatores r₁ e r₂ acima, e afirmam que ela passa no teste de mildness de Anick. O Teorema 7.2 relaciona a apresentação mild ao graduado da série central inferior. Nossa comparação confirma que os relatores diagramáticos da Etapa 186 têm o mesmo ideal inicial integral de Lie, com a identificação x=X₂, y=X₁, z=X₃.

## 4. Escopo lógico
**Demonstrado:** fatorações exatas dos três relatores; termos iniciais de Magnus; igualdade sobre Z dos ideais de Lie homogêneos gerados pelos termos iniciais.

**Ainda não demonstrado:** sequência explícita de transformações de Tietze que leve a apresentação de três relatores à apresentação de dois relatores; identidade de clausura normal que prove que um relator de grupo é consequência dos outros dois; identificação do sistema periférico completo sob a mudança de meridianos.

A dependência linear dos termos iniciais não implica, por si só, dependência na clausura normal do grupo livre. Portanto, a conclusão desta etapa é uma ponte rigorosa no graduado, não uma equivalência exata de apresentações.

## 5. Consequência
A comparação de grau três confirma a compatibilidade dos relatores diagramáticos com o ideal inicial usado na apresentação mild publicada. Ela não substitui a justificativa topológica da apresentação mild nem amplia automaticamente o argumento integral da Etapa 211. A classificação das camadas continua apoiada na apresentação mild de Suciu–Wang e no argumento da Etapa 211.

## Referência
A. I. Suciu e H. Wang, *Cup products, lower central series, and holonomy Lie algebras*, J. Pure Appl. Algebra 223 (2019), 3359–3385, Teorema 7.2 e Exemplo 7.7; arXiv:1701.07768.

## Próxima etapa
Etapa 213 — investigar a redundância exata dos três relatores de Wirtinger: procurar uma identidade de produto de conjugados que coloque um relator na clausura normal dos outros dois, ou demonstrar que a equivalência exige uma mudança explícita de meridianos. Não inferir redundância exata apenas da relação linear entre termos iniciais.
