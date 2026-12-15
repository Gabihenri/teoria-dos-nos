# Etapa 274 — Auditoria do núcleo semissimplicial já construído — 15/12/2026

## 1. Correção do plano herdado

A proposta inicial desta etapa era reconstruir do zero o complexo tridimensional compacto. A inspeção do HEAD da branch \`main\) revelou que isso repetiria trabalho já concluído nas Etapas 230–232.

A Etapa 230 construiu a decomposição por oito tetraedros truncados, com os 16 emparelhamentos de hexágonos derivados da Tabela 2.2 de Ibarra–Mathews–Purcell. A Etapa 231 detectou incidências não regulares: laços no quociente e hexágonos com vértices/arestas repetidos. A Etapa 232 resolveu precisamente essa dificuldade com subdivisão baricêntrica por flags locais e quociente semissimplicial.

Portanto, **o complexo tridimensional semissimplicial compacto já existe no repositório**. A próxima tarefa não é reconstruí-lo, mas construir e auditar a aplicação de restrição de cochains entre seu subcomplexo de fronteira e o complexo semissimplicial total.

## 2. Modelo disponível no HEAD auditado

O script \`scripts/borromean_semisimplicial_core.py\` define:
- oito posets locais de tetraedros truncados;
- 3.496 flags locais;
- identificações induzidas pelos 16 pares de hexágonos;
- simplexos semissimpliciais como órbitas de ocorrências de flags, sem colapsar ocorrências com os mesmos conjuntos de vértices globais.

As contagens quocientadas registradas e verificadas por asserções no script são:
\[
(f_0,f_1,f_2,f_3)=(128,800,1248,576).
\]
A característica de Euler calculada é zero.

O código verifica as identidades dos mapas de faces, \(\partial^2=0\), a contagem da fronteira baricêntrica
\[
(f_0,f_1,f_2)_{\partial}=(96,288,192),
\]
e as duplicações de conjuntos de vértices que justificam manter a estrutura semissimplicial:
\[
(48,76,32)
\]
em dimensões 1, 2 e 3, respectivamente.

Também registra postos \((127,670,576)\) e números de Betti \((1,3,2,0)\) sobre \(\mathbb F_2,\mathbb F_3,\mathbb F_{1000003}\). Isso é evidência computacional em três corpos, não cálculo da homologia integral nem prova isolada de ausência de torção.

## 3. O que a auditoria evita

Não devemos:
1. reconstruir outra triangulação global concorrente;
2. identificar simplexos apenas pelo conjunto de vértices;
3. usar diretamente os 36 IDs de arestas do toro da Etapa 271 como se fossem IDs de arestas do modelo semissimplicial 3D;
4. afirmar que a fronteira semissimplicial já está marcada componente a componente apenas porque a contagem agregada coincide;
5. afirmar que a extensão explícita de \(u_\mu\) já foi calculada.

A fronteira do modelo 3D é a subdivisão baricêntrica das 32 faces triangulares de truncamento. O toro da *knot strand* é uma das três componentes, identificada previamente como a componente com 24 triângulos antes da subdivisão. Falta transportar essa identificação até as 192 faces baricêntricas correspondentes e explicitar o mapa entre as arestas \(e_1,\ldots,e_{36}\) da Etapa 271 e as arestas da fronteira semissimplicial.

## 4. Formulação correta do problema de extensão em cochains

Sejam \(C_*^{ss}(M)\) as cadeias semissimpliciais do núcleo compacto e \(C_*^{ss}(T_s)\) as cadeias do subcomplexo de fronteira da cúspide strand. A inclusão induz
\[
i_\#:C_*^{ss}(T_s)\to C_*^{ss}(M),
\]
e, por dualização,
\[
i^*:C^*_{ss}(M;\mathbb Z)\to C^*_{ss}(T_s;\mathbb Z).
\]

O problema computacional preciso é encontrar \(U\in C^1_{ss}(M;\mathbb Z)\) tal que
\[
\delta U=0
\]
e cuja restrição \(i^*U\) represente a classe \([u_\mu]\) da Etapa 272.

Não é obrigatório que \(i^*U\) coincida termo a termo com a cochain periférica já escolhida: basta que
\[
i^*U-u_\mu=\delta h
\]
para alguma \(h\in C^0_{ss}(T_s;\mathbb Z)\). Se quisermos igualdade literal, precisamos impor essa condição mais forte como restrição adicional no sistema inteiro.

A classe longitudinal \([u_\lambda]\) não pode ser restrição de uma classe global de \(H^1(M;\mathbb Z)\), conforme a Etapa 273. Assim, o sistema de extensão deve ser montado para \(u_\mu\), não para ambos os geradores.

## 5. Resultado da Etapa 274

**Resultado documental e estrutural:** o núcleo semissimplicial 3D está construído e auditado no repositório; não deve ser refeito. O gargalo foi localizado com maior precisão: falta a marcação componente a componente do subcomplexo de fronteira e o mapa de cadeias entre a triangulação de 24 triângulos do toro strand e sua subdivisão baricêntrica dentro do complexo 3D.

**Nenhuma extensão explícita de cochain foi reivindicada nesta etapa.** Não foi resolvido um sistema linear inteiro para \(U\), nem calculado um representante global nas 800 arestas semissimpliciais.

## 6. Próxima etapa — Etapa 275

1. Extrair do script semissimplicial as órbitas de flags que pertencem às faces de truncamento.
2. Separá-las nas três componentes de fronteira usando as classes de cúspide já auditadas.
3. Identificar a componente strand (24 triângulos originais; 192 triângulos baricêntricos).
4. Construir explicitamente o mapa de subdivisão das 36 arestas \(e_i\) para cadeias de arestas baricêntricas.
5. Transportar \(u_\mu\) para a fronteira semissimplicial.
6. Resolver sobre os inteiros o sistema \(\delta U=0\) com a condição de restrição em classe, certificando a solução e a igualdade de períodos.

A Etapa 275 deve usar o script existente como fonte única das incidências, evitando duplicar a transcrição da Tabela 2.2.

## 7. Referências internas e externas

- Etapas 230–232 deste diário e \`scripts/borromean_compact_core_audit.py\`, \`scripts/borromean_cusp_truncation_audit.py\), \`scripts/borromean_semisimplicial_core.py\`.
- D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, seção 2.1, Tabela 2.2. https://arxiv.org/abs/2504.09901

**Classificação:** auditoria de continuidade e especificação algorítmica; sem novo teorema topológico e sem alegação de novidade.
