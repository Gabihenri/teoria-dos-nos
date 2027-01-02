# Auditoria do Capítulo 11 — triangulação do espessamento ribbon

**Data:** 02/01/2027  
**Fonte:** `docs/pesquisa/11-triangulacao-ribbon-superficie-seifert.md`  
**Classificação:** CORRIGIR ANTES DA LIBERAÇÃO EDITORIAL. As contagens são reproduzidas pelo verificador, mas a construção é abstrata e não um embedding espacial do trevo.

## 1. Construção combinatória

Dois hexágonos representam os discos (D_0,D_1); três retângulos representam as bandas (B_0,B_1,B_2). Os lados curtos de cada retângulo são colados aos lados alternados dos hexágonos com reversão dos extremos, compatível com as orientações. Cada polígono é triangulado por um vértice central.

## 2. Verificação computacional

O script `simulacoes/triangulacao_ribbon_trevo.py` implementa as identificações por union-find, triangula os cinco polígonos, calcula incidências e verifica orientações opostas nas arestas internas, conectividade e ciclos de fronteira. As asserções exigem:
[
V=17,quad E=42,quad F=24,quad E_{\partial}=12,quad b=1.
]
Logo,
[
\chi=V-E+F=17-42+24=-1,
\qquad
-1=2-2g-1,
\qquad g=1.
]
O ciclo de fronteira tem 12 arestas. As contagens são internamente consistentes com uma superfície compacta, conexa e orientável de gênero um com uma componente de fronteira.

## 3. Limitação espacial

A triangulação é do espessamento ribbon abstrato. O script não atribui coordenadas em (mathbb R^3), não incorpora os sinais de cruzamento do diagrama e não certifica que a fronteira espacial seja o trevo. Portanto, não pode ser rotulada como triangulação PL da superfície de Seifert espacial do trevo. Essa ressalva está presente na fonte e foi preservada.

## 4. Correções editoriais

A fonte usa delimitadores matemáticos incompletos em alguns trechos e a expressão textual `(mathbb R^3)`. A conversão LaTeX deve normalizar essas expressões, manter as contagens e evitar transformar a afirmação abstrata em uma alegação de embedding espacial.

## 5. Decisão

Conversão de trabalho autorizada, sem liberação editorial. Compilação, inspeção visual e revisão bibliográfica continuam pendentes. Nenhuma alegação de originalidade ou prioridade é feita.
