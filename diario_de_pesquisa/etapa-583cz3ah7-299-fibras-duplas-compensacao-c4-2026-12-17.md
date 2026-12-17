# Etapa 583-CZ.3-AH.7.299 — fibras duplas, arestas booleanas e compensação por fibras grandes

**Data:** 17/12/2026  
**Branch:** \`main\`

## 1. Estrutura exata de uma fibra dupla

Considere a aplicação monotônica
\[
\Phi(S)=\bigcup_{i\in S}B_i,\qquad S\subseteq[m].
\]
Se uma fibra tem exatamente dois elementos, digamos \(\Phi(S)=\Phi(T)=Y\), então \(S,T\) precisam ser comparáveis por inclusão. Se fossem incomparáveis, \(S\cup T\) seria uma terceira representação de \(Y\).

Suponha \(S\subsetneq T\). Como
\[
\bigcup_{i\in T\setminus S}B_i\subseteq Y,
\]
todo subconjunto intermediário \(S\cup R\), com \(R\subseteq T\setminus S\), também teria união \(Y\). Portanto, se a fibra tem exatamente dois elementos, necessariamente \(|T\setminus S|=1\).

**Lema provado — certificado de fibra dupla.** Toda fibra de cardinalidade exatamente 2 é uma aresta do reticulado booleano: existe um único índice \(i\notin S\) tal que
\[
\Phi(S)=\Phi(S\cup\{i\})=Y,
\]
e esses são os únicos dois representantes de \(Y\).

Há uma interpretação adicional: \(S\) é uma cobertura inclusion-minimal de \(Y\) pelos geradores, pois a retirada de qualquer \(j\in S\) não pode preservar a união; caso contrário, haveria um terceiro representante. Além disso, \(B_i\subseteq Y\) é um gerador adicional redundante, e nenhum outro índice fora de \(S\cup\{i\}\) pode ter gerador contido em \(Y\).

## 2. Identidade que isola a compensação

Se \(n_Y=|\Phi^{-1}(Y)|\), então
\[
2E-3\Delta=\sum_Y(n_Y-1)(n_Y-3).
\]
Separando fibras duplas e fibras grandes:
\[
\boxed{
2E-3\Delta=
\sum_{Y:n_Y\geq4}(n_Y-1)(n_Y-3)
-
\#\{Y:n_Y=2\}.
}
\]
Assim, a conjectura auxiliar restrita equivale exatamente a dizer que a contribuição positiva das fibras de tamanho pelo menos 4 compensa o número de fibras duplas. Fibras triplas não contribuem para nenhum dos lados.

## 3. Censo ordenado exato 4×4, refinado por fibras

Enumeramos novamente as \(15^4=50.625\) famílias ordenadas de quatro geradores não vazios em universo de quatro elementos, retendo as famílias conectadas, cobridoras e com \(C_4\).

| Número de fibras duplas | Famílias |
|---:|---:|
| 0 | 11.221 |
| 1 | 13.104 |
| 2 | 5.328 |
| 3 | 960 |
| **Total** | **30.613** |

Não aparecem famílias com quatro ou mais fibras duplas.

Defina
\[
D=\#\{Y:n_Y=2\},\qquad
P=\sum_{Y:n_Y\geq4}(n_Y-1)(n_Y-3),\qquad
\sigma=P-D.
\]
A distribuição exata fornece:

| \(D\) | Menor \(P-D\) | Testemunha (máscaras dos geradores) |
|---:|---:|---|
| 0 | 0 | (3, 3, 5, 9) |
| 1 | 5 | (1, 3, 6, 11) |
| 2 | 13 | (1, 3, 6, 14) |
| 3 | 3 | (1, 3, 5, 11) |

Portanto, no censo 4×4, toda família com pelo menos uma fibra dupla apresenta compensação estritamente positiva; a igualdade global só ocorre quando não há fibras duplas e nenhuma fibra de tamanho pelo menos 4. Foram observados 54 perfis distintos de multiplicidades das fibras.

Esses valores são resultados computacionais exatos no universo finito enumerado, não uma prova para dimensão arbitrária.

## 4. Verificação reproduzível

Arquivos:
- \`scripts/verify_stage583cz3ah7_299_double_fibre_compensation.py\`
- \`scripts/tests/test_stage583cz3ah7_299_double_fibre_compensation.py\`
- \`.github/workflows/verify-stage583cz3ah7-299.yml\`

O verificador:
1. enumera todas as 50.625 famílias ordenadas;
2. identifica conectividade, cobertura e \(C_4\);
3. calcula as fibras exatas;
4. certifica que cada fibra dupla corresponde a uma aresta do reticulado booleano;
5. calcula \(D,P,\sigma\), os histogramas e as testemunhas de menor folga;
6. testa a identidade de compensação no censo.

## 5. Próxima linha de prova

O lema transforma a dificuldade em estudar coberturas mínimas únicas \(S\) de uma união \(Y\), acompanhadas por exatamente um gerador externo \(B_i\subseteq Y\). A presença de \(C_4\) na família completa precisa forçar outras uniões \(Z\) com fibras maiores, de modo a compensar essas arestas redundantes.

Uma estratégia concreta é separar:
- \(C_4\) inteiramente dentro do cover mínimo \(S\);
- \(C_4\) entre o gerador redundante \(i\) e um elemento de \(S\);
- \(C_4\) envolvendo índices externos a \(S\cup\{i\}\).

A AH.7.292 já fornece uma obstrução quando um cover mínimo não-unitário tem \(m-1\) geradores: nesse caso ele é uma estrela de pares e não pode conter \(C_4\). A condição de fibra dupla pode permitir aplicar essa obstrução a covers menores, mas isso ainda precisa ser demonstrado.

## 6. Estado científico

**Provado:** caracterização de toda fibra dupla como aresta booleana; identidade de compensação \(2E-3\Delta=P-D\).

**Computacionalmente exato:** censo ordenado 4×4 com \(C_4\), distribuição de fibras duplas e menores folgas condicionais.

**Conjectura em aberto:** \(P\geq D\) para toda família conectada, cobradora e com \(C_4\), em dimensão arbitrária.

**Conjectura principal em aberto:** \(\mu\leq2^{m-1}\) sob as mesmas hipóteses estruturais.
