# Etapa 230 — Núcleo compacto: truncamento tridimensional da triangulação ideal — 15/12/2026

## 1. Objetivo

A partir da triangulação ideal de oito tetraedros (Etapa 228) e dos três links de cúspide (Etapa 229), construímos agora a decomposição celular poliedral do núcleo compacto obtido pelo truncamento dos vértices ideais.

O objetivo desta etapa é identificar todas as células globais e auditar as colagens. Não afirmamos ainda que o resultado seja um complexo simplicial.

## 2. Modelo local do tetraedro truncado

Em cada tetraedro ideal, rotulamos os quatro vértices originais por 0,1,2,3. Após truncar os vértices, os 12 vértices do poliedro truncado são pares ordenados
\[
(u,v),\qquad u\ne v,
\]
onde (u,v) representa o ponto próximo de u sobre a aresta original uv.

As faces são:
- quatro triângulos de truncamento, um para cada u, com vértices (u,v), v≠u;
- quatro hexágonos, um para cada face original f, cujos seis vértices são (u,v) com u,v∈f, u≠v.

As colagens dos tetraedros ideais identificam os hexágonos. Se a aplicação da face é φ:f→f', então o mapa na face truncada é
\[
(u,v)\longmapsto(\varphi(u),\varphi(v)).
\]
Essa fórmula também determina as identificações das arestas e vértices dos hexágonos. As faces triangulares de truncamento não são coladas entre si: elas formam a fronteira do núcleo compacto.

## 3. Contagem global de células

A auditoria das 16 colagens de pares de hexágonos produz:

| Dimensão | Células globais | Descrição |
|---|---:|---|
| 0 | 16 | vértices |
| 1 | 56 | 48 arestas de fronteira + 8 arestas interiores |
| 2 | 48 | 32 triângulos de fronteira + 16 hexágonos internos |
| 3 | 8 | poliedros truncados |

A contagem de arestas é obtida por união disjunta das ocorrências locais:
- cada uma das 48 classes de arestas de fronteira contém exatamente duas ocorrências locais, em acordo com a Etapa 229;
- as 48 ocorrências locais das arestas longas formam oito classes interiores, com multiplicidades
  \[
  4,4,6,6,6,6,8,8.
  \]

As 16 classes globais de vértices coincidem com os 16 vértices da triangulação de fronteira. Isso ocorre porque todo vértice do poliedro truncado está em uma face triangular de truncamento.

## 4. Característica de Euler e fronteira

Para o núcleo compacto, a característica de Euler da decomposição celular é
\[
\chi(\overline M)=16-56+48-8=0.
\]

Na fronteira, temos 16 vértices, 48 arestas e 32 triângulos:
\[
\chi(\partial\overline M)=16-48+32=0.
\]
A Etapa 229 verificou que a fronteira tem três componentes conexas, cada uma um toro. A contagem global também é compatível com essa decomposição.

A característica de Euler zero é uma verificação necessária, mas não prova isoladamente que a variedade é o exterior Borromeano. A identificação topológica vem da triangulação ideal de partida e das colagens herdadas da fonte.

## 5. Auditoria computacional

O script scripts/borromean_compact_core_audit.py:
1. transcreve os 32 emparelhamentos de faces da Tabela 2.2;
2. verifica que todas as colagens são recíprocas;
3. implementa os vértices truncados (u,v);
4. constrói as classes de vértices, arestas curtas de fronteira e arestas longas interiores;
5. verifica 16 vértices, 48 arestas de fronteira, oito arestas interiores e 48 faces globais;
6. verifica as multiplicidades das classes de arestas interiores;
7. verifica χ(M̄)=0 e a contagem celular da fronteira.

A execução local foi testada com aritmética inteira e estruturas disjoint-set; todas as asserções passaram.

## 6. Limite: decomposição celular não é ainda complexo simplicial

O núcleo compacto está agora descrito por oito poliedros truncados colados por hexágonos. Essa é uma decomposição celular poliedral explícita. Não aplicamos Alexander–Whitney diretamente a ela.

Para obter um complexo simplicial genuíno, precisamos construir uma subdivisão que respeite todas as incidências e identificações do quociente. Uma estratégia segura é:
1. preservar cópias distintas das incidências locais;
2. construir a subdivisão baricêntrica no nível de cada poliedro e de suas faces;
3. impor as identificações apenas depois de subdividir, usando os mapas induzidos;
4. detectar e resolver eventuais simplex repetidos ou identificações degeneradas;
5. verificar que cada face de simplex aparece com a incidência correta e que ∂²=0.

Apenas depois dessas verificações construiremos o complexo de cadeias e o produto de Alexander–Whitney.

Portanto, esta etapa não calcula cohomologia com produto, cochains primitivas ou o produto de Massey. O avanço obtido é a construção e auditoria da decomposição celular compacta.

## 7. Referência

- D. Ibarra, D. V. Mathews e J. S. Purcell, “On Geometric Triangulations of Double Twist Knots”, arXiv:2504.09901, seção 2.1, Tabela 2.2 e Figura 2.3. A triangulação ideal e suas colagens são dados importados da literatura.

Não reivindicamos novidade para a triangulação ou para a topologia do exterior Borromeano.

## 8. Próxima etapa

Etapa 231 — construir uma subdivisão simplicial global e explícita da decomposição celular truncada. A implementação deverá trabalhar com flags de incidências, não apenas com rótulos de células já quocientadas, para evitar colapsos indevidos. Verificaremos os simplexos, as matrizes de fronteira e ∂²=0, bem como a triangulação induzida nas três componentes toroidais da fronteira. Só então passaremos ao complexo de cochains e ao produto de Alexander–Whitney.


## Nota corretiva incorporada após a Etapa 231

A contagem acima deve ser interpretada como contagem de órbitas de células locais. A auditoria posterior detectou oito ocorrências de arestas com extremos identificados e oito hexágonos com incidências repetidas. Portanto, não se deve inferir desta contagem que o quociente já seja uma CW-complex regular. Ver Etapa 231 e o script borromean_flag_degeneracy_audit.py. A característica de Euler calculada é, nesta fase, uma soma alternada de órbitas; a estrutura celular regular e o complexo de cadeias ainda precisam ser construídos.
