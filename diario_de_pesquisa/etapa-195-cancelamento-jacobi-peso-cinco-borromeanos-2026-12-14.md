# Etapa 195 — Cancelamento explícito da relação de peso quatro — 14/12/2026

## 1. Objetivo

Na Etapa 194, o produto \(P=R_1R_2R_3\) teve termo inicial de grau quatro
\[
P^{(4)}=-[X_1,r_2]+[X_2,r_1]+[X_2,r_2]-[X_3,r_1],
\]
com \(r_i=R_i^{(3)}\). Agora construímos uma palavra no fecho normal dos relatores cujo termo de grau quatro cancela exatamente esse polinômio.

## 2. Conjugados e corretores

Para \(j,i\in\{1,2,3\}\), definimos a palavra
\[
C_{j,i}=m_jR_im_j^{-1}R_i^{-1}.
\]
Como \(R_i\) é relator, \(C_{j,i}\) pertence ao fecho normal dos relatores. Sua expansão começa em grau quatro e satisfaz
\[
C_{j,i}^{(4)}=[X_j,r_i].
\]
A igualdade é conferida diretamente pela multiplicação das séries de Magnus.

Escolhemos:
\[
Q=P\,C_{1,2}\,C_{2,1}^{-1}\,C_{2,2}^{-1}\,C_{3,1}.
\]
A contribuição de grau quatro dos quatro corretores é
\[
[X_1,r_2]-[X_2,r_1]-[X_2,r_2]+[X_3,r_1]
=-P^{(4)}.
\]
Portanto, os termos de graus zero a quatro de \(E(Q)-1\) são nulos.

## 3. Relação inicial de peso cinco

A expansão exata até grau cinco dá \(Q^{(5)}\ne0\), com 58 monômios associativos não nulos. Usando a base de Lyndon de comprimento cinco, com a bracketing padrão e a ordem \(1<2<3\), sua decomposição é:
\[
\begin{aligned}
Q^{(5)}={}&-b_{11322}+b_{12123}-b_{12322}+b_{12323}\\
&+b_{12332}+b_{13132}-b_{13222}+b_{13232}.
\end{aligned}
\]
Aqui \(b_w\) denota o comutador de Lyndon padrão associado à palavra \(w\), não a palavra associativa isolada.

A decomposição foi obtida por eliminação triangular integral na base de Lyndon. O resíduo associativo após subtrair os oito termos é exatamente zero. Assim, o cálculo identifica uma relação inicial não nula de peso cinco no ideal de Lie associado ao fecho normal.

## 4. Interpretação e limite

O resultado fornece um elemento explícito do submódulo de relações em grau cinco. Ele demonstra que a relação de Jacobi levantada não deve ser simplesmente descartada depois de se observar seu termo de grau quatro: o cancelamento por conjugados deixa uma contribuição de peso cinco.

Isso ainda não determina o submódulo completo de relações iniciais de peso cinco. Precisamos gerar e reduzir todas as dependências relevantes do fecho normal, incluindo:
- colchetes de \(L_2\) com as relações líderes de grau três;
- colchetes de \(L_1\) com relações líderes de grau quatro;
- outras elevações de syzygies entre relatores e conjugados;
- possíveis dependências integrais que não aparecem apenas no posto racional.

Consequentemente, não declaramos o posto nem a torção de \(G_5/G_6\).

## 5. Verificação computacional

O script \`scripts/borromean_g5_jacobi_lift.py\`:
1. reconstrói os relatores exatos da apresentação da Etapa 186;
2. calcula suas expansões de Magnus em coeficientes inteiros até grau cinco;
3. forma \(P\), os quatro corretores \(C_{j,i}\) e a palavra \(Q\);
4. confirma que os termos de graus zero a quatro de \(E(Q)-1\) desaparecem;
5. confirma que o termo de grau cinco tem 58 monômios associativos;
6. enumera as 48 palavras de Lyndon de comprimento cinco, constrói suas bracketing padrão e faz eliminação triangular;
7. confirma os oito coeficientes exibidos e resíduo final nulo.

A prova de que \(Q\) pertence ao fecho normal é algébrica: \(P\) é produto de relatores e cada \(C_{j,i}\) é produto de um conjugado de relator por seu inverso. O script verifica a expansão e a decomposição, não substitui a análise completa do módulo de syzygies.

## 6. Conclusão

Resultado demonstrado para esta construção:
\[
\boxed{\text{Existe uma relação inicial não nula explícita em peso cinco.}}
\]
A relação está no submódulo inicial do fecho normal. O cálculo ainda não é uma apresentação completa desse submódulo e não determina \(G_5/G_6\).

## 7. Referências

- W. Magnus, A. Karrass e D. Solitar, *Combinatorial Group Theory* — expansões de Magnus e grupos apresentados.
- C. Reutenauer, *Free Lie Algebras* — bracketing de Lyndon e bases integrais de álgebras de Lie livres.
- Etapas 186, 192–194 deste diário — apresentação, relações de pesos três e quatro e expansões exatas.

Bibliografia preliminar e não exaustiva.

## 8. Próxima etapa

Etapa 196 — construir sistematicamente os geradores de peso cinco provenientes de \([L_2,r_i]\) e \([L_1,s_j]\), acrescentar a relação obtida nesta etapa e comparar os módulos por posto racional e invariantes integrais, mantendo separadas as relações candidatas das que já foram provadas como geradores do ideal inicial completo.
