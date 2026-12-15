# Etapa 193 — Preparação e auditoria combinatória do grau cinco — 14/12/2026

## 1. Objetivo

Iniciamos o estudo de:
\[
G_5/G_6,\qquad G_q=\gamma_q(G).
\]
O grupo \(G\) é o grupo do complemento do enlace borromeano, com a apresentação meridiana e o sistema periférico fixados nas etapas anteriores.

A pergunta não é simplesmente a dimensão da parte livre de grau cinco. É preciso determinar o submódulo de relações que chega a esse grau, incluindo as relações obtidas por conjugação e as novas relações iniciais que podem surgir de cancelamentos entre relatores e seus conjugados.

## 2. Dimensão do espaço de Lie livre

Pelo teorema de Witt, para três geradores:
\[
\operatorname{rank}L_n(3)=\frac1n\sum_{d\mid n}\mu(d)\,3^{n/d}.
\]
Em \(n=5\), como 5 é primo:
\[
\boxed{\operatorname{rank}L_5(3)=\frac{3^5-3}{5}=48.}
\]

Uma enumeração direta das palavras de Lyndon de comprimento cinco na ordem \(1<2<3\) fornece exatamente 48 palavras. A lista integral está no script reproduzível desta etapa. Isso confirma a dimensão prevista por Witt por uma contagem independente.

Este número é a dimensão do espaço livre \(L_5(3)\), não o posto de \(G_5/G_6\).

## 3. Fontes de relações no grau cinco

Os termos iniciais dos três relatores periféricos têm grau três e satisfazem a identidade de Jacobi:
\[
r_1=[X_1,[X_2,X_3]],\quad
r_2=[X_2,[X_3,X_1]],\quad
r_3=[X_3,[X_1,X_2]],\quad
r_1+r_2+r_3=0.
\]

A auditoria do grau cinco precisa incluir, no mínimo:

1. Colchetes de peso dois com os termos iniciais \(r_i\), isto é, contribuições do tipo \([L_2,r_i]\).
2. Colchetes de peso um com as relações iniciais de grau quatro obtidas na Etapa 192.
3. Elevações de dependências entre as relações de graus três e quatro. Uma combinação cujos termos de graus inferiores se cancelam pode produzir uma nova relação inicial de grau cinco.
4. Os termos homogêneos superiores das palavras exatas dos relatores. Eles são necessários para calcular corretamente as elevações das dependências, mesmo que não constituam, isoladamente, novas relações iniciais.

Portanto, não é válido concluir que o posto das relações de grau cinco seja apenas o posto de uma lista de colchetes \([L_2,r_i]\). Essa lista pode não capturar todas as relações iniciais do fecho normal.

## 4. Auditoria da etapa anterior e critério de rigor

A Etapa 192 calculou seis relações independentes em grau quatro e exibiu um menor unimodular. O cálculo linear em grau quatro é uma evidência integral forte. Para estendê-lo ao grau cinco, precisamos ainda auditar o módulo de syzygies da apresentação filtrada: não basta propagar mecanicamente as seis relações homogêneas.

Nesta etapa, portanto, não declaramos ainda um valor para \(\operatorname{rank}(G_5/G_6)\), nem afirmamos ausência de torção. O valor 48 é o único resultado fechado aqui.

A próxima auditoria deverá construir as expansões de Magnus dos relatores exatos até grau cinco, formar as relações e suas dependências em graus três e quatro, e calcular o submódulo inicial integral em grau cinco. O cálculo deverá usar forma normal/eliminação verificável, posto racional e invariantes de Smith ou menores maximais para detectar torção.

## 5. Verificação computacional

O script \`scripts/borromean_g5_preliminary.py\`:
- enumera as palavras de Lyndon de comprimento cinco;
- confirma que a contagem é 48;
- calcula a fórmula de Witt para o grau cinco;
- testa que cada palavra listada é estritamente menor que todos os seus rotações cíclicas não triviais.

A enumeração é exata. Ela verifica somente a dimensão livre; não tenta antecipar o quociente do grupo.

## 6. Conclusão provisória

Temos:
\[
\operatorname{rank}L_5(3)=48.
\]
Ainda está em aberto, nesta trilha, a determinação de \(G_5/G_6\). A classificação exige a auditoria das syzygies da apresentação periférica filtrada.

## 7. Referências

- C. Reutenauer, *Free Lie Algebras*, Oxford University Press — palavras de Lyndon e bases de álgebras de Lie livres.
- W. Magnus, A. Karrass e D. Solitar, *Combinatorial Group Theory* — expansões de Magnus e séries centrais inferiores.
- Etapas 186–192 deste diário — apresentação meridiana, longitudes, relações periféricas e auditoria dos graus três e quatro.

Bibliografia preliminar e não exaustiva.

## 8. Próxima etapa

Etapa 194 — calcular as expansões de Magnus dos três relatores exatos até grau cinco e construir as primeiras relações candidatas do submódulo inicial de peso cinco, sem ainda pressupor que elas gerem todo o módulo.
