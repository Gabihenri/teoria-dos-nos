# Etapa 276 — Mapa de subdivisão baricêntrica da cúspide strand — 15/12/2026

## 1. Correção explícita da contagem anterior

A Etapa 275 indicou incorretamente 192 2-simplexos para a cúspide strand. Esse número é da fronteira inteira. A separação correta, agora obtida no quociente de flags, é:
\[
(f_0,f_1,f_2)(T_s)=(72,216,144).
\]
As duas cúspides crossing-circle contribuem 24 triângulos cada; a strand contribui 144. Portanto, \(24+24+144=192\) triângulos na fronteira total.

A característica de Euler do subcomplexo strand é
\[
72-216+144=0,
\]
compatível com o toro.

A Etapa 275 foi corrigida no próprio arquivo do diário.

## 2. Extração do subcomplexo strand

O cálculo parte exclusivamente de:
- \`scripts/borromean_semisimplicial_core.py\`, que gera os 3.496 flags locais e o quociente pelas 16 colagens;
- \`scripts/borromean_strand_cusp_edge_orbits.py\), que contém os 24 triângulos periféricos, os emparelhamentos de lados e as 36 órbitas de arestas;
- \`scripts/borromean_mark_cusp_components.py\), cuja identificação da componente strand foi auditada na etapa anterior.

Um flag pertence à subdivisão de um triângulo de truncamento \(T_{t,u}\) se todas as células que o compõem pertencem à face local \(T_{t,u}\). Filtrando os 24 triângulos com \(u=1,2,3\), e mantendo as órbitas semissimpliciais de flags (não apenas conjuntos de vértices), obtêm-se:
\[
72\text{ vértices},\quad216\text{ arestas},\quad144\text{ faces}.
\]

## 3. Correspondência das 36 arestas antigas

Para cada ocorrência de lado \((T_{t,u},w)\), os dois extremos são as células locais de vértice correspondentes aos dois rótulos distintos de \(u,w\); a célula de aresta é a célula curta
\[
(t,\mathrm{s},u,\{x,y\}).
\]
As duas ocorrências locais de cada uma das 36 órbitas antigas foram transportadas para flags vértice–aresta no quociente. Em todos os 36 casos, as duas ocorrências deram exatamente os mesmos dois flags globais, com os mesmos extremos. Não houve colisões entre os 72 flags resultantes.

Os IDs abaixo são os índices internos determinísticos das órbitas de flags produzidas pela ordem de enumeração do script, não rótulos geométricos independentes do algoritmo.

| Aresta antiga | Flag do extremo global menor | Flag do extremo global maior |
|---|---:|---:|
| e01 | 52 | 55 |
| e02 | 49 | 54 |
| e03 | 48 | 51 |
| e04 | 61 | 64 |
| e05 | 58 | 63 |
| e06 | 57 | 60 |
| e07 | 70 | 73 |
| e08 | 67 | 72 |
| e09 | 66 | 69 |
| e10 | 489 | 492 |
| e11 | 501 | 498 |
| e12 | 500 | 495 |
| e13 | 510 | 507 |
| e14 | 509 | 504 |
| e15 | 926 | 929 |
| e16 | 923 | 928 |
| e17 | 935 | 938 |
| e18 | 932 | 937 |
| e19 | 947 | 944 |
| e20 | 941 | 946 |
| e21 | 940 | 943 |
| e22 | 1366 | 1363 |
| e23 | 1372 | 1375 |
| e24 | 1381 | 1384 |
| e25 | 1802 | 1797 |
| e26 | 1799 | 1796 |
| e27 | 1811 | 1806 |
| e28 | 1808 | 1805 |
| e29 | 1820 | 1815 |
| e30 | 1817 | 1814 |
| e31 | 2248 | 2243 |
| e32 | 2257 | 2252 |
| e33 | 2676 | 2671 |
| e34 | 2685 | 2680 |
| e35 | 2694 | 2689 |
| e36 | 2691 | 2688 |

Com a orientação antiga de cada \(e_i\) do vértice global menor para o maior, o mapa de subdivisão em cadeias é
\[
S_1(e_i)=
[\text{flag do extremo menor}]
-
[\text{flag do extremo maior}].
\]
O sinal é importante: os IDs dos flags não precisam estar em ordem numérica.

## 4. Subdivisão das 24 faces e verificação de cadeia

Para cada triângulo antigo orientado \(\sigma=[v_0,v_1,v_2]\), com o sinal de orientação propagado \(\varepsilon_\sigma\), foram construídos os seis flags máximos:
\[
S_2(\sigma)=
\varepsilon_\sigma
\sum_{\pi\in S_3}\operatorname{sgn}(\pi)
[v_{\pi(0)}<e_{\pi(0)\pi(1)}<\sigma].
\]
O resultado contém exatamente 144 2-simplexos distintos.

A verificação exata foi feita face a face:
\[
\partial S_2(\sigma)=S_1(\partial\sigma)
\]
para as 24 faces antigas. Também foi verificada a identidade
\[
\partial S_1(e_i)=S_0(\partial e_i)
\]
para as 36 arestas, usando as fronteiras reais dos dois flags vértice–aresta e a identificação consistente dos 12 vértices antigos.

Portanto, o mapa de subdivisão é um mapa de cadeias nos graus 0, 1 e 2, e não apenas uma correspondência de incidências.

## 5. Script reproduzível e verificações

Novo script:
\`scripts/borromean_strand_cusp_subdivision_map.py\`.

O script importa os dois modelos anteriores como fontes canônicas, suprime apenas a saída incidental do script de arestas durante a importação e contém asserções para:
- contagens strand \((72,216,144)\);
- concordância das duas ocorrências de cada aresta antiga;
- 72 flags vértice–aresta distintos;
- 144 faces subdivididas;
- identidade \(\partial S_2=S_1\partial\) nas 24 faces;
- identidade \(\partial S_1=S_0\partial\) nas 36 arestas;
- consistência global dos 12 vértices periféricos.

A implementação foi conferida por reprodução independente das mesmas construções combinatórias e das 24 identidades de fronteira.

## 6. O que foi e não foi obtido

**Obtido:** o mapa de subdivisão \(S_*\) entre a triangulação periférica antiga e o subcomplexo baricêntrico da cúspide strand, com orientações e identidades de cadeia verificadas.

**Ainda não obtido:** uma cochain \(U\) nas 800 arestas do núcleo 3D que satisfaça \(\delta U=0\) e cuja restrição represente \([u_\mu]\). O mapa construído permite agora impor corretamente as equações
\[
U(S_1(e_i))=u_\mu(e_i),
\]
mas essas equações, sozinhas, não provam que \(U\) seja cociclo no núcleo. Tampouco foi identificada ainda a cúspide strand com um índice específico \(m_i\) do diagrama de Meilhan.

## 7. Próxima etapa — Etapa 277

1. Construir a matriz de cobordo integral do subcomplexo strand baricêntrico.
2. Impor as 144 equações de cociclo nas faces e as 36 equações de período/restrição induzidas por \(S_1\).
3. Encontrar uma cochain periférica integral explícita e verificar se sua classe é \([u_\mu]\).
4. Só então levantar as condições ao complexo semissimplicial 3D e resolver o sistema global de 800 variáveis.

## 8. Classificação

Resultado combinatório e de cadeias exato no modelo finito, com verificações integrais de sinais e fronteiras. Não é ainda uma extensão cohomológica ao núcleo e não constitui alegação de novidade topológica.
