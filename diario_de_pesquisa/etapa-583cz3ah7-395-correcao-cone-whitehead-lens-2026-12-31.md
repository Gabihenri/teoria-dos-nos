# Etapa 583-CZ.3-AH.7.395 — correção da análise integral do cone e estado da torção de Whitehead

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`  
**Escopo:** trilha de espaços lens, sem alterar as demais frentes da pesquisa.

## 1. Objetivo

Registrar criticamente a análise feita nesta conversa sobre uma tentativa de mapa de cadeias entre os modelos celulares de (L(7,1)) e (L(7,2)). Esta etapa é corretiva: não homologa a equivalência, não calcula a torção de Whitehead e não substitui os capítulos 19–29.

## 2. Correção aritmética no capítulo 21

O texto do capítulo 21 afirma (1\cdot2\equiv2^2\pmod7), o que é falso, pois (2^2\equiv4\pmod7). O critério homotópico continua satisfeito, mas deve-se escolher (m=3) ou (m=4), já que
[
3^2\equiv4^2\equiv2\pmod7.
]
A conclusão (L(7,1)\simeq L(7,2)), baseada no critério quadrático citado no capítulo, não é afetada. A correção textual do capítulo 21 permanece pendente; este registro não altera aquele arquivo.

## 3. Dados algébricos em exame

Usa-se (R=\mathbb Z[C_7]=\mathbb Z[t]/(t^7-1)), (N=1+t+\cdots+t^6) e o ideal de aumento (I=\ker\varepsilon).

O cone anteriormente proposto foi escrito com as diferenciais
[
d_1=(1-t,\ 1),
\quad
d_2=\begin{pmatrix}N&1+t\\0&-(1-t^2)\end{pmatrix},
\]
[
d_3=\begin{pmatrix}1-t^4&2\\0&-N\end{pmatrix},
\quad
d_4=\begin{pmatrix}F_3\\-(1-t^2)\end{pmatrix},
]
com (F_3=1+t-t^2-t^3+t^4+t^5-t^6).

Essas matrizes são mantidas aqui como um candidato formal que exige verificação integral independente. A sua origem depende de convenções de módulos, do twist semilinear e da construção geométrica do mapa. Não devem ser tratadas como o cone de uma equivalência celular efetiva sem essa derivação.

## 4. Cálculo local correto do núcleo de (d_2)

Para ((x,y)\in\ker d_2), as equações são
[
(1-t^2)y=0,\qquad Nx+(1+t)y=0.
]
Como (t^2) gera (C_7), o núcleo da multiplicação por (1-t^2) em (R) é (\mathbb ZN). Logo (y=bN) para algum (b\in\mathbb Z). Como ((1+t)N=2N) e (Nx=\varepsilon(x)N), a segunda equação equivale a
[
\varepsilon(x)=-2b.
]
Portanto, a projeção ((x,bN)\mapsto x) identifica, como grupos abelianos, (\ker d_2) com
[
J=\{x\in R:\varepsilon(x)\in2\mathbb Z\}.
]

Sob a mesma identificação, a imagem de (d_3) corresponde a
[
(1-t^4)R+2R=I+2R=J,
]
pois (t^4) também gera (C_7), de modo que ((1-t^4)R=I). Assim, para estas matrizes e esta identificação,
[
\ker d_2=\operatorname{im}d_3
]
como subgrupos abelianos. Esse cálculo local não certifica, por si só, a exatidão nos demais graus nem a origem geométrica do cone.

## 5. Correção de uma inferência anterior sobre projetividade

A sequência
[
0\longrightarrow J\longrightarrow R
\xrightarrow{\bar\varepsilon}\mathbb Z/2\mathbb Z
\longrightarrow0
]
é exata. Foi anteriormente alegado que, se (J) fosse projetivo, a sequência se dividiria. Essa inferência é inválida: a projetividade do núcleo não implica, em geral, a cisão de uma sequência curta exata. A propriedade de projetividade do quociente garantiria a cisão, não a do submódulo.

Consequentemente, a não projetividade de (J) **não foi demonstrada** pelo argumento apresentado. A questão fica em aberto e requer um argumento independente, por exemplo via critérios de módulos projetivos, restrição a subanéis apropriados ou invariantes adequados. Nenhuma conclusão sobre contratibilidade (R)-linear deve ser extraída desta sequência sem prova adicional.

## 6. Estado epistemológico consolidado

| Item | Estado |
|---|---|
| Correção (m=3) ou (m=4) na congruência do capítulo 21 | Dedução aritmética direta |
| Identificação abeliana de (\ker d_2) com (J) para as matrizes candidatas | Demonstrada acima |
| Igualdade (\ker d_2=\operatorname{im}d_3) para as matrizes candidatas | Demonstrada acima |
| Exatidão integral em todos os graus do cone | Não certificada nesta etapa |
| Projetividade ou não projetividade de (J) | Em aberto; argumento anterior retirado |
| Derivação do cone a partir de uma equivalência celular efetiva | Em aberto |
| Contração (R)-linear | Não construída |
| Torção específica em (\operatorname{Wh}(C_7)) | Em aberto |

## 7. Próximas tarefas, sem repetição

1. Fixar explicitamente as convenções de módulos e o mapa semilinear, e rederivar cada identidade de mapa de cadeias.
2. Verificar todas as composições e a homologia integral do cone candidato com certificados reproduzíveis, sem reutilizar como fatos os resultados numéricos não documentados anteriormente.
3. Determinar se o mapa de cadeias é induzido por uma equivalência celular geométrica de grau apropriado.
4. Somente após obter uma equivalência simples ou uma equivalência homotópica efetiva, construir o complexo relativo adequado e calcular a classe em (\operatorname{Wh}(C_7)).

## 8. Limites

Esta etapa não executa CI, não adiciona script de verificação e não declara homologação computacional. Os resultados acima são cálculos algébricos escritos diretamente e devem ser formalizados em verificador antes de receberem selo de CI. O arquivo registra correções e pendências para impedir que conclusões retiradas ou não verificadas sejam reutilizadas como premissas.

