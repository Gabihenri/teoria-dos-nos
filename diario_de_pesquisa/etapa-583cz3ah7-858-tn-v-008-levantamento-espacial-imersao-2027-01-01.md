# AH.7.858 — levantamento espacial e auditoria de imersão da candidata PL

**Data:** 01/01/2027  
**Estado:** verificador implementado; CI pendente.

A AH.857 mostrou um cruzamento geométrico por par nas amostras das 109 células abertas. A AH.858 aborda uma questão distinta: a informação over/under e a possibilidade de levantar a candidata planar a uma família de arcos espaciais sem colisões.

A construção candidata atribui alturas constantes e distintas aos três fios:
\[
z_A=2,\qquad z_B=1,\qquad z_C=0.
\]
Logo, quaisquer pontos de fios diferentes têm coordenadas z distintas; interseções projetadas não são colisões espaciais. A ordem de altura é A>B>C em todo instante, não apenas nos extremos.

Para que a família seja uma isotopia de arcos, cada fio também precisa permanecer embutido. A AH.858 reexecuta os certificados AH.851 e AH.853 para pares não adjacentes do mesmo fio e acrescenta uma auditoria dos pares de segmentos adjacentes. Para segmentos adjacentes, uma colinearidade com produto escalar não positivo indicaria retorno/ sobreposição; zeros de comprimento indicariam degeneração. Esses eventos são decididos por polinômios exatos.

Se a CI aprovar todos esses testes, a família PL será uma família contínua de embeddings do tangle, com seis extremos fixos. Pelo teorema de extensão de isotopia para subvariedades compactas, a isotopia de embeddings admite extensão ambiente, relativa aos extremos fixos.

**Limite:** a conclusão vale para a candidata PL levantada com alturas constantes indicada acima. Não transforma automaticamente toda representação gráfica em prova, nem afirma resultados para isotopias diferentes. A dependência nos certificados AH.851/AH.853 deve permanecer explícita.

Verificador: `verificadores/tn_v_008_spatial_lift_embedding.py`. Workflow: `.github/workflows/tn-v-008-spatial-lift-embedding.yml`.
