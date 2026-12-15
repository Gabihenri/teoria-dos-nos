# Etapa 147 — Conjugação orientada e auditoria das figuras de Snape — 14/12/2026

## 1. Objetivo

A Etapa 146 identificou o subgrupo de simetrias que preserva a orientação ambiente e mostrou que as duas involuções fortes não são conjugadas dentro dele. Nesta etapa, voltamos ao texto integral de Snape para verificar a definição de equivalência, a afirmação sobre as duas inversões da Figura 1.6 e a relação com as Figuras 1.8 e 1.9.

O resultado é uma correção textual precisa: a equivalência definida por Snape corresponde à conjugação no subgrupo que preserva a orientação ambiente, e não à conjugação no grupo completo. A frase que associa as duas inversões da Figura 1.6 à conjugação pela simetria periódica de período dois é incompatível com a apresentação diedral dada pelo próprio autor.

## 2. Definição formal e grupo completo

Snape, Definição 1.2.1, define uma strong inversion como uma involução \(h\) que preserva a orientação de \(S^3\), preserva o nó como conjunto e tem conjunto fixo circular que o intersecta em dois pontos. A equivalência entre \((K,h)\) e \((K',h')\) exige um homeomorfismo \(f:S^3\to S^3\) que:
\[
f(K)=K',\qquad fhf^{-1}=h',
\]
e que **preserva a orientação de \(S^3\)**.

No Exemplo 1.1.40, o grupo completo de simetrias do figure-eight é:
\[
\operatorname{Sym}(4_1)=D_4
=\langle r,s\mid r^4=s^2=1,\ srs=r^{-1}\rangle.
\]
O texto classifica:
- \(r,r^3\): simetrias anfiquirais positivas de ordem quatro;
- \(r^2\): simetria periódica de período dois;
- \(s,sr^2\): as duas strong inversions;
- \(sr,sr^3\): simetrias anfiquirais negativas de ordem dois.

Pelas definições de Snape, uma simetria anfiquiral positiva reverte a orientação ambiente e preserva a orientação do nó. Logo \(r\) e \(r^3\) revertem a orientação ambiente; \(r^2\) preserva a orientação ambiente.

## 3. O subgrupo correto para equivalência

A aplicação de sinal de orientação ambiente:
\[
\varepsilon:\operatorname{Sym}(4_1)\to\{\pm1\}
\]
tem:
\[
\varepsilon(r)=-1,\qquad \varepsilon(s)=+1.
\]
Portanto:
\[
\operatorname{Sym}^{+}(4_1)=\ker\varepsilon
=\{1,r^2,s,sr^2\}.
\]
Como \(r^2\) é central e \(s\) comuta com \(r^2\), temos:
\[
\operatorname{Sym}^{+}(4_1)\cong
\mathbb Z_2\times\mathbb Z_2.
\]
Esse subgrupo é abeliano. Assim:
\[
gsg^{-1}=s,\qquad
g(sr^2)g^{-1}=sr^2
\quad\text{para todo }g\in\operatorname{Sym}^{+}(4_1).
\]
As duas inversões fortes não são conjugadas no subgrupo que preserva a orientação ambiente.

No grupo completo, entretanto:
\[
rsr^{-1}=sr^2.
\]
O conjugador \(r\) reverte a orientação de \(S^3\), logo não satisfaz a definição de equivalência de pares fortemente invertidos.

**Conclusão formal:** as duas strong inversions são duas classes distintas segundo a equivalência definida por Snape, embora sejam conjugadas se se permitir conjugadores que revertem a orientação ambiente.

## 4. Correção da frase da Definição 1.2.1

Na linha em que Snape afirma que uma classe de equivalência de strong inversion corresponde à classe de conjugação de uma strong inversion em \(\operatorname{Sym}(K)\), a afirmação precisa ser refinada:
\[
\boxed{\text{as classes de equivalência correspondem às classes de conjugação em }
\operatorname{Sym}^{+}(K).}
\]
A razão é direta: a definição de equivalência exige homeomorfismo ambiente preservador da orientação, enquanto \(\operatorname{Sym}(K)\) é o grupo completo e contém classes que revertem a orientação ambiente.

Para o figure-eight, usar \(\operatorname{Sym}(4_1)\) sem restringir ao subgrupo orientado confundiria as duas strong inversions \(s\) e \(sr^2\), pois elas são conjugadas por \(r\). A restrição a \(\operatorname{Sym}^{+}(4_1)\) preserva a distinção que Snape também declara na Figura 1.8 e na discussão da Figura 1.9.

## 5. Auditoria da frase sobre a Figura 1.6

Na discussão da Figura 1.6, Snape descreve:
- a simetria periódica como rotação de meia-volta em torno do eixo que passa pelo centro do plano vermelho;
- as duas strong inversions como rotações de meia-volta em torno dos eixos numerados 2 e 4.

Logo depois, no Exemplo 1.1.40, o autor identifica a simetria periódica de período dois com \(r^2\). Porém, na Definição 1.2.1, afirma que as duas inversões exibidas na Figura 1.6 são conjugadas pela simetria periódica.

Isso não é compatível com a apresentação do Exemplo 1.1.40:
\[
r^2sr^{-2}=s,
\]
pois \(r^2\) é central. A conjugação que troca as inversões é:
\[
rsr^{-1}=sr^2,
\]
e o conjugador \(r\) é a simetria anfiquiral positiva de ordem quatro, que reverte a orientação ambiente.

Portanto, a frase da Definição 1.2.1 não pode ser interpretada literalmente como conjugação por \(r^2\). Há uma inconsistência entre essa frase e a identificação algébrica da simetria periódica no Exemplo 1.1.40. Não inferimos qual eixo ou rótulo da figura estaria incorreto; registramos apenas a incompatibilidade algébrica demonstrável.

## 6. Figuras 1.8 e 1.9 e a relação de espelhamento

Snape apresenta a Figura 1.8 como duas inversões fortes distintas. Na Figura 1.9, mostra duas vistas adicionais e nomeia os diagramas \((4_1,h_1)\) e \((4_1,h_2)\), respectivamente à esquerda e à direita.

O texto posterior afirma que os dois diagramas da Figura 1.9 são imagens especulares e que os pares são distintos como strong inversions. Isso é compatível com a análise acima:
- uma reflexão ambiente não preserva a orientação de \(S^3\);
- portanto, a imagem especular não fornece uma equivalência permitida pela Definição 1.2.1;
- a conjugação que troca as duas involuções no grupo completo usa um elemento que reverte a orientação ambiente.

A Proposição 1.2.9 de Snape, atribuída a Sakuma, trata explicitamente do strongly invertible mirror. Para o caso de período dois, afirma que o espelho fortemente invertível de uma das classes é equivalente à outra. Isso não significa que as duas classes originais sejam equivalentes entre si.

## 7. O que as figuras não permitem identificar

A Figura 1.9 fixa os rótulos \(h_1\) e \(h_2\) para os dois diagramas de Sakuma:
\[
I_1(2;1),\qquad I_1(-2;-1).
\]
O atlas kht++ também distingue “Symmetry 1” e “Symmetry 2” nos exemplos \(4_1^1\) e \(4_1^2\).

Entretanto, nem a apresentação abstrata \(D_4\), nem os sinais de orientação, nem as transcrições de palavras Morse identificam qual automorfismo da triangulação marcada \(H\) corresponde ao diagrama esquerdo \(h_1\), e qual corresponde ao direito \(h_2\). A atribuição individual exige um mapa geométrico marcado entre:
1. a triangulação canônica de \(m004\);
2. a realização do eixo fixo da involução;
3. a posição orientada dos dois pontos em que o eixo encontra o nó;
4. o diagrama de Sakuma com sua orientação e seu enquadramento.

A mesma falta de mapa impede associar um dos quatro pontos \(\{Q_0,Q_2,m_4,m_{11}\}\) ao extremo noroeste e, assim, determinar o puncture especial \(*\).

## 8. Resultado e classificação

- **Demonstrado:** a equivalência de strong inversions definida por Snape exige conjugador que preserva a orientação de \(S^3\).
- **Demonstrado:** o subgrupo relevante é \(\operatorname{Sym}^{+}(4_1)=\{1,r^2,s,sr^2\}\cong V_4\).
- **Demonstrado:** as duas involuções fortes \(s\) e \(sr^2\) não são conjugadas em \(\operatorname{Sym}^{+}(4_1)\).
- **Demonstrado:** elas são conjugadas no grupo completo por \(r\), que reverte a orientação ambiente.
- **Correção textual:** a frase que associa a conjugação das duas inversões da Figura 1.6 à simetria periódica de período dois \(r^2\) contradiz a centralidade de \(r^2\).
- **Correção conceitual:** a correspondência entre equivalência de pares e conjugação deve usar \(\operatorname{Sym}^{+}(K)\), não o grupo completo \(\operatorname{Sym}(K)\).
- **Não determinado:** se \(H=h_1\) ou \(H=h_2\).
- **Não determinado:** qual entrada kht++ corresponde a \(H\).
- **Não determinado:** qual dos quatro pontos fixos periféricos é o puncture especial \(*\).

## 9. Próximo passo

A Etapa 148 deve voltar à geometria marcada, mas agora com um critério algébrico de validação: qualquer identificação entre o eixo de \(H\) e um diagrama \(h_i\) deve preservar a orientação ambiente. O teste deve comparar a orientação do eixo, a ordem dos dois pontos de interseção com o nó e a ação induzida na periferia. Não usar conjugação por \(r\) como equivalência.

Se não for possível extrair esses dados de Snape, Sakuma e kht++, a próxima etapa deve procurar uma realização exata das isometrias da triangulação \(m004\) no modelo hiperbólico, e não continuar inferindo a partir de desenhos esquemáticos.

## 10. Referências

- M. Snape, *Homological Invariants of Strongly Invertible Knots*, PhD thesis, University of Glasgow, 2018, Definitions 1.1.32 and 1.2.1; Example 1.1.40; Figures 1.6, 1.8 and 1.9; Proposition 1.2.9; Example 1.2.12. https://theses.gla.ac.uk/39015/1/2018SnapePhD.pdf
- M. Sakuma, “On Strongly Invertible Knots”, *Algebraic and Topological Theories* (1985), pp. 176–196. https://math.cs.kitami-it.ac.jp/~kouno/paper/Sakuma1985.pdf
- SnapPy 3.3.2, “Additional Classes”, descrição de SymmetryGroup e isometries(). https://snappy.computop.org/additional_classes.html
- kht++, exemplos de inversões fortes do figure-eight: https://cbz20.raspberryip.com/code/khtpp/examples/strong_inversions/2-bridge_knots/4_1-1.html e https://cbz20.raspberryip.com/code/khtpp/examples/strong_inversions/2-bridge_knots/4_1-2.html
- Diário de pesquisa, Etapas 139–146.
