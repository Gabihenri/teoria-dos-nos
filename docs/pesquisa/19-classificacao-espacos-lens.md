# Classificação dos espaços lens: grupo fundamental, orientação e torção

## 1. Convenções

Adotamos \(L(p,q)\), com \(p\geq1\) e \(\gcd(p,q)=1\), considerando \(q\) módulo \(p\). Para \(p=1\), \(L(1,0)\cong S^3\). As afirmações de classificação abaixo seguem a convenção de Massuyeau: \(q'\equiv q^{\pm1}\) caracteriza equivalência que preserva orientação; ao esquecer a orientação, acrescenta-se o sinal negativo.

## 2. Grupo fundamental e homologia

O recobrimento universal de \(L(p,q)\) é \(S^3\), com grupo de transformações de deck cíclico de ordem \(p\). Logo
\[
\boxed{\pi_1(L(p,q))\cong\mathbb Z/p\mathbb Z,\qquad
H_1(L(p,q);\mathbb Z)\cong\mathbb Z/p\mathbb Z.}
\]
O parâmetro \(q\) não aparece nesses grupos. Portanto, eles não classificam os espaços lens.

**Exemplo.** \(L(7,1)\) e \(L(7,2)\) têm o mesmo grupo fundamental e a mesma homologia. Mas as órbitas não orientadas são
\[
\mathcal O_7(1)=\{1,6\},\qquad
\mathcal O_7(2)=\{2,3,4,5\}.
\]
São disjuntas; pelo teorema de classificação, os espaços não são homeomorfos, mesmo permitindo reversão de orientação.

## 3. Teorema de classificação de Reidemeister

Para \(p\geq2\) e \(q,q'\) unidades em \(\mathbb Z/p\mathbb Z\), na convenção adotada:

**Homeomorfismo que preserva orientação**
\[
\boxed{L(p,q)\cong_+L(p,q')
\iff q'\equiv q\ \text{ou}\ q^{-1}\pmod p.}
\]

**Homeomorfismo sem fixar orientação**
\[
\boxed{L(p,q)\cong L(p,q')
\iff q'\equiv \pm q^{\pm1}\pmod p.}
\]
A suficiência decorre de simetrias da decomposição em dois toros sólidos. A necessidade é o conteúdo profundo da classificação clássica, obtida por Reidemeister com a torção que leva seu nome. Não apresentamos aqui uma nova demonstração desse teorema.

| Congruência | Interpretação |
|---|---|
| \(q'\equiv q\) ou \(q^{-1}\) | Preserva orientação |
| \(q'\equiv -q\) ou \(-q^{-1}\) | Equivalência após permitir reversão |

Atenção: parâmetros de fontes com convenções distintas não devem ser comparados sem converter orientação e bases periféricas.

## 4. Aplicação às cirurgias do trevo

No capítulo 18, para a inclinação primitiva \(P\mu+Q\lambda\), o critério de Moser é \(|P-6Q|=1\), e a identificação usada, com as ressalvas de orientação ali registradas, é
\[
X(P/Q)\cong L(P,9Q).
\]
Para \(p=|P|\geq2\), reduzimos \(q_{\rm lens}=9Q\) módulo \(p\). Esse parâmetro é invertível: se um primo dividisse \(P\) e \(9Q\), dividiria \(P\) e \(Q\), pois \(P\not\equiv0\pmod3\) quando \(P-6Q=\pm1\), contradizendo \(\gcd(P,Q)=1\).

| Cirurgia | Parâmetro lens | Classe modular |
|---|---|---|
| \(5/1\) | \(L(5,9)\) | \(q\equiv4\pmod5\) |
| \(7/1\) | \(L(7,9)\) | \(q\equiv2\pmod7\) |

No primeiro caso, \(4^{-1}\equiv4\pmod5\). No segundo, a órbita não orientada de 2 é \(\{2,3,4,5\}\). São verificações modulares dos exemplos, não uma demonstração do teorema de Moser.

## 5. Papel da torção de Reidemeister

A homologia e o grupo fundamental registram somente \(p\). A torção de Reidemeister usa informação mais fina do complexo celular com coeficientes locais associados a representações do grupo fundamental. Para espaços lens, ela distingue parâmetros que os grupos anteriores não separam e fundamenta a classificação.

A cadeia lógica é: homologia e grupo fundamental fornecem condições necessárias, mas insuficientes; a torção contém informação adicional; o teorema clássico traduz essa informação nas congruências da seção 3. Não calculamos a torção explicitamente neste capítulo.

## 6. Verificador modular

O programa simulacoes/classificacao_lens.py:
- verifica coprimalidade e inversos modulares;
- calcula órbitas orientadas e não orientadas;
- compara \(L(7,1)\) e \(L(7,2)\);
- verifica os parâmetros \(L(5,9)\) e \(L(7,9)\) provenientes dos exemplos de cirurgia.

Ele verifica aritmética modular finita; não constrói homeomorfismos, não calcula a torção e não prova a classificação topológica.

## 7. Estado epistemológico

- **Teorema clássico aplicado:** classificação de Reidemeister dos espaços lens.
- **Consequência algébrica:** grupo fundamental e primeira homologia cíclicos de ordem \(p\).
- **Verificação computacional:** inversos e órbitas modulares para exemplos concretos.
- **Limite:** código não prova homeomorfismos nem a classificação geral.
- **Convenção:** equivalência orientada e não orientada foram explicitamente separadas.

## Referências

- G. Massuyeau, *An introduction to the abelian Reidemeister torsion of three-dimensional manifolds*, definição e teorema de classificação dos espaços lens. [Texto em acesso aberto](https://ambp.centre-mersenne.org/item/10.5802/ambp.294.pdf).
- K. Reidemeister, trabalho clássico de 1935 sobre classificação combinatória de espaços lens por torção.
- J. H. Przytycki e A. Yasuhara, “Symmetry of Links and Classification of Lens Spaces”, *Geometriae Dedicata* 98 (2003), 57–61, DOI: 10.1023/A:1024008222682.
- D. Rolfsen, *Knots and Links*, Publish or Perish, 1976.
