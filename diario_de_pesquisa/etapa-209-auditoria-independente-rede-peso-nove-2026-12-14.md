# Etapa 209 — Auditoria independente da rede explícita em peso nove — 14/12/2026

## 1. Objetivo

Reproduzir independentemente o posto racional da família de 1944 relações explícitas de peso nove construída por comutação sucessiva dos levantamentos de peso oito com os três meridianos.

## 2. Construção

Partimos dos dois elementos independentes de peso três:
\[
r_1=[X_1,[X_2,X_3]],\qquad
r_2=[X_2,[X_3,X_1]].
\]
A terceira relação cíclica é dependente pela identidade de Jacobi. A construção de peso cinco, seis, sete e oito segue a família já registrada nas etapas anteriores. Comutando os 648 elementos de peso oito com cada um dos três geradores, obtemos:
\[
3\cdot648=1944
\]
vetores de peso nove.

## 3. Auditoria racional

Foi implementada uma segunda rotina de eliminação esparsa usando aritmética racional exata (Fraction), com pivôs normalizados e eliminação exata. Ela reconstrói os 1944 vetores em palavras associativas de comprimento nove, sem usar os postos da matriz bilateral completa.

Resultado:
\[
\boxed{\operatorname{rank}_{\mathbb Q}(R_9)=1244}.
\]
A rotina também calculou os postos sobre três corpos finitos:
\[
\mathbb F_{1000003},\quad
\mathbb F_{1000033},\quad
\mathbb F_{1000037}.
\]
Cada um retornou 1244. Como o posto racional foi calculado diretamente com frações, o valor 1244 para a família explícita está certificado independentemente do cálculo modular.

## 4. Alcance lógico

Cada vetor é o termo inicial de um elemento obtido no fecho normal dos relatores, por comutadores sucessivos com meridianos. Portanto, a família fornece 1244 direções independentes de relações em peso nove:
\[
\dim_{\mathbb Q}(J_9\cap L_9)\geq1244.
\]

O cálculo não monta nem elimina racionalmente as 21324 colunas do completamento bilateral completo. Assim, não fornece a desigualdade inversa. A dimensão exata da interseção, a forma de Smith e a torção permanecem em aberto.

## 5. Reprodutibilidade

O script \`scripts/borromean_g9_candidate_rank_audit.py\` reconstrói os 1944 vetores, calcula o posto com Fraction e confere três reduções modulares. Sua finalidade é deliberadamente limitada à rede explícita.

## 6. Próxima etapa

Etapa 210 — procurar um certificado de posto superior para a matriz bilateral completa. A prioridade será reduzir a matriz por estrutura de palavras e syzygies antes de recorrer à eliminação densa. Não se deve apresentar o posto 1244 da rede candidata como posto da interseção total.
