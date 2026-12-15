# Etapa 260 — Confronto entre ocorrências gráficas e vértices combinatórios — 15/12/2026

## 1. Fonte primária

Inspecionada diretamente a página impressa 5 do artigo de Ibarra, Mathews e Purcell, *On Geometric Triangulations of Double Twist Knots*, Figura 2.3(B):
https://www.danielmathews.info/wp-content/uploads/2026/01/DoubleTwistTriang.pdf

A figura mostra a vizinhança da cúspide da strand com as direções μ e λ, os triângulos rotulados Δ_i^j e os pontos geométricos r, r', x, y, p.

## 2. Inventário visual dos pontos marcados

Na representação plana da Figura 2.3(B), identificam-se 13 ocorrências gráficas marcadas:
- cinco pontos na borda superior, rotulados na ordem (r,x,r',x,r);
- cinco pontos na linha intermediária, rotulados (y,p,y,p,y);
- três pontos vermelhos na borda inferior, sem rótulos textuais individuais.

Os dois pontos (p) são azuis; os demais pontos destacados são vermelhos. Os 13 pontos são ocorrências do desenho, não automaticamente 13 vértices distintos do toro quociente.

## 3. Confronto com a reconstrução combinatória

A Etapa 259, a partir dos face pairings da Tabela 2.2, produziu 12 classes de incidências de extremidade para os vértices do link da cúspide. O confronto imediato revela que a lista visual de 13 pontos marcados não pode ser identificada termo a termo com as 12 classes sem especificar as identificações de borda/periodicidade.

Se todos os pontos marcados forem representantes de vértices do link e não houver outros vértices, a passagem de 13 ocorrências desenhadas para 12 classes globais exige pelo menos uma identificação líquida. A figura, isoladamente, não fornece uma tabela textual que diga qual par de ocorrências é identificado. Não atribuímos essa identificação por semelhança de rótulo.

A repetição dos nomes (r), (x) e (y) é informação relevante, mas não basta para decidir quais ocorrências são identificadas no quociente. Em particular, duas ocorrências com o mesmo rótulo podem ser representantes de um mesmo vértice, ou podem estar associadas a pontos diferentes da construção antes da colagem.

## 4. Triângulos e adjacências

A Figura 2.3(B) apresenta 24 regiões triangulares. A tabela combinatória derivada da Tabela 2.2 também possui 24 triângulos indexados por ((t,v)). Essa coincidência de cardinalidade é necessária, mas não estabelece a correspondência entre os triângulos.

Para uma identificação marcada é necessário comparar, simultaneamente:
1. o rótulo do tetraedro (Delta_i^j);
2. os três vértices gráficos de cada triângulo;
3. as três classes de incidência (V_k) correspondentes;
4. os três lados e seus pareamentos;
5. a orientação de cada triângulo.

A tabela da Etapa 259 fornece o lado combinatório, mas ainda não existe uma transcrição completa das 24 faces gráficas com vértices ordenados e pareamentos. Portanto não é possível atribuir de modo demonstrado (V_0,ldots,V_{11}) a (r,r',x,y,p).

## 5. Conclusão da etapa

**Resultado:** inventário visual explícito de 13 pontos marcados e detecção de uma obstrução concreta à correspondência ingênua com as 12 classes combinatórias.

**Não concluído:** identificação de qual ocorrência gráfica se cola a qual; bijeção entre pontos gráficos e classes (V_k); isomorfismo marcado dos 24 triângulos; ciclos periféricos μ e λ.

**Correção metodológica:** a contagem de 12 vértices combinatórios não deve ser usada para adivinhar uma identificação entre pontos gráficos. A relação deve sair dos mapas de face e da incidência triangular completa.

## 6. Próximo passo

Construir um grafo de adjacência dos 24 triângulos diretamente da figura: cada triângulo receberá um identificador de ocorrência e três lados nomeados; cada lado compartilhado será pareado por incidência visual; as ocorrências de borda serão mantidas distintas até que as colagens possam ser provadas. Depois comparar o grafo marcado com o complexo semissimplicial calculado a partir da Tabela 2.2.

Não há alegação de novidade. Trata-se da auditoria de uma triangulação publicada.
