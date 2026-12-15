# Etapa 459 — colchete de Kauffman e polinômio de Jones — 15/12/2026

## 1. Objetivo e convenções

Iniciamos a construção do polinômio de Jones a partir do colchete de Kauffman. Fixamos explicitamente uma convenção para evitar misturar fórmulas de fontes que trocam as duas resoluções ou usam variáveis recíprocas.

Usaremos:
\[
\langle\bigcirc\rangle=1,\qquad
\langle D\sqcup\bigcirc\rangle=\delta\langle D\rangle,
\qquad \delta=-A^2-A^{-2},
\]
e a relação local
\[
\langle\raisebox{-0.15em}{\(\text{cruzamento positivo}\)}\rangle
=A\langle D_0\rangle+A^{-1}\langle D_1\rangle.
\]
A resolução oposta tem os coeficientes trocados. A notação pictórica \(D_0,D_1\) depende da convenção gráfica; o que importa é manter a atribuição consistente em todo o cálculo.

O colchete é um invariante de isotopia regular: é invariante por RII e RIII, mas muda por fatores \(-A^{\pm3}\) sob RI. Para um diagrama orientado \(D\), com writhe \(w(D)=n_+-n_-\), definimos
\[
f_D(A)=(-A^3)^{-w(D)}\langle D\rangle.
\]
A normalização cancela exatamente a mudança de RI; portanto \(f_D\) é invariante pelos três movimentos. Adotamos a variável \(q=A^{-4}\), de modo que \(V_D(q)=f_D(A)|_{A=q^{-1/4}}\).

## 2. Relação de laço e movimentos

A relação de laço é
\[
\delta=-A^2-A^{-2}.
\]
Ela é determinada pela exigência de que a composição de dois cruzamentos opostos (RII) seja a identidade. Na álgebra de Temperley–Lieb, com gerador \(e_i\), temos
\[
e_i^2=\delta e_i,\qquad
g_i=A\,1+A^{-1}e_i,\qquad
g_i^{-1}=A^{-1}1+A e_i.
\]
Então
\[
g_i g_i^{-1}
=1+(A^2+A^{-2}+\delta)e_i
=1.
\]
Isto verifica RII.

Para RIII, a relação de trança é
\[
g_1g_2g_1=g_2g_1g_2.
\]
Ela segue da expansão dos dois lados usando
\[
e_1e_2e_1=e_1,\quad e_2e_1e_2=e_2,\quad
e_i^2=\delta e_i.
\]
O script expande e reduz os dois lados simbolicamente na álgebra de Temperley–Lieb de três fios. Assim, a prova local algébrica de RIII fica separada da verificação de um diagrama particular.

Para RI, um laço positivo multiplica o colchete por
\[
A\delta+A^{-1}=-A^3,
\]
e um laço negativo por
\[
A^{-1}\delta+A=-A^{-3}.
\]
Como o writhe muda respectivamente em \(+1\) ou \(-1\), o fator \((-A^3)^{-w}\) cancela os dois fatores. Com o teorema de Reidemeister, \(f_D\) depende apenas do enlace orientado.

## 3. Cálculo do trevo positivo

O trevo direito é o fecho da trança positiva de duas fitas \(\sigma_1^3\). Na álgebra de Temperley–Lieb de dois fios:
\[
g=A\,1+A^{-1}e,\qquad e^2=\delta e.
\]
O fecho diagramático satisfaz
\[
\operatorname{cl}(1)=\delta,\qquad \operatorname{cl}(e)=1.
\]
Expandindo \(g^3\) e aplicando essas regras, obtemos
\[
\boxed{\langle 3_1^+\rangle=-A^5-A^{-3}+A^{-7}.}
\]
O writhe do diagrama é \(w=3\). Logo
\[
f_{3_1^+}(A)=(-A^3)^{-3}\langle 3_1^+\rangle
=A^{-4}+A^{-12}-A^{-16}.
\]
Com \(q=A^{-4}\):
\[
\boxed{V_{3_1^+}(q)=q+q^3-q^4.}
\]
A convenção alternativa que troca \(q\) por \(q^{-1}\), ou que usa o trevo espelhado, apresenta o polinômio recíproco. Por isso a orientação do cruzamento e a substituição da variável foram explicitadas.

## 4. Verificação computacional

O script usa SymPy e uma álgebra de Temperley–Lieb com redução exata de palavras. Verifica dez identidades:
1. valor do laço;
2. fator do laço positivo;
3. fator do laço negativo;
4. identidade de RII;
5. relação de trança correspondente a RIII;
6. colchete do trevo;
7. normalização pelo writhe;
8. polinômio de Jones na variável \(q=A^{-4}\);
9–10. cancelamento de RI após normalização, para ambos os sinais.

A expansão é simbólica exata, sem aproximações numéricas.

## 5. Relação com o polinômio de Alexander

Na etapa 457 obtivemos, para o trevo,
\[
\Delta(t)=t^2-t+1.
\]
Nesta etapa obtivemos
\[
V(q)=q+q^3-q^4.
\]
São invariantes diferentes e suas variáveis estão normalizadas de maneira independente. Não se deve comparar os coeficientes diretamente nem supor que um determine o outro. Ambos distinguem o trevo do nó trivial; o Jones também distingue o trevo de seu espelho sob a convenção adotada.

## 6. Fontes e auditoria

- Louis H. Kauffman, *Knots*, seções sobre Reidemeister, bracket e Jones: definição da normalização pelo writhe e cálculo do trevo.
- Jacob Rasmussen, *Knots, Polynomials, and Categorification*, seção 1.4: definição por resoluções, soma sobre estados e demonstração da invariância por Reidemeister.
- Notas de Stanford, *Kauffman brackets and the Jones polynomial*: relação de skein e invariância regular.

As fontes usam convenções distintas para a ordem das resoluções e para a variável. As fórmulas aqui foram fixadas de modo coerente e verificadas entre si. Não há alegação de originalidade.

## 7. Limites e próxima etapa

O verificador demonstra identidades locais na álgebra de Temperley–Lieb e calcula o fecho da trança de duas fitas. Não implementa ainda um parser geral de diagramas planares nem prova por código que todo diagrama pode ser reduzido por estados. A prova de invariância geral usa o teorema de Reidemeister e as identidades locais.

Etapa 460 — construir uma implementação geral do colchete por soma de estados para diagramas codificados por permutações/conexões, testar unknot, Hopf e trevo, e comparar espelhamento \(q\leftrightarrow q^{-1}\).

## Arquivos

- Verificador: \`scripts/borromean_stage459_kauffman_jones.py\`
- Certificado: \`certificados/borromean_stage459_kauffman_jones.json\`
- Workflow: \`.github/workflows/borromean-stage459.yml\`

**Status:** aguardando CI.
