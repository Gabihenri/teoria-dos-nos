# Auditoria e conversão LaTeX — Capítulo 27: determinante das unidades de Bass em C7

Data: 02/01/2027  
Fonte localizada pelo índice: `docs/pesquisa/27-determinante-bass-c7.md`  
LaTeX: `latex/volume-I/chapters/ch27-bass-determinant-c7.tex`

## Proveniência

O caminho foi obtido da entrada “Determinante das unidades de Bass em C7” no arquivo `docs/pesquisa/index.md`. A fonte integral foi lida antes da conversão; não se inferiu o caminho por numeração ou convenção de nomes.

## Auditoria matemática e limites

- Para (u_{2,3}), a avaliação não trivial é ((1+zeta_7^j)^3); sua norma relativa, em (j=1), é ((2+alpha)^3=alpha^{-6}eta^{-6}), com vetor ((-6,-6)).
- Para (u_{3,6}), a avaliação não trivial é ((1+zeta_7^j+zeta_7^{2j})^6); a norma relativa é ((1+alpha)^{12}=eta^{-12}), com vetor ((0,-12)).
- As coordenadas da norma relativa formam (B_N=egin{pmatrix}-6&0\-6&-12end{pmatrix}), determinante absoluto 72.
- Dividir as coordenadas logarítmicas por 2 produz (B=egin{pmatrix}-3&0\-3&-6end{pmatrix}), determinante absoluto 18, sob a identificação da unidade ciclotômica módulo raízes com a unidade real correspondente e o índice de unidades de Hasse igual a 1 para condutor primo 7. A conversão mantém essa hipótese explícita; não trata a divisão por 2 como operação automática em qualquer reticulado.
- A afirmação de índice 6 em (operatorname{Wh}(C_7)) é mantida como condicional à identificação integral da imagem e do subgrupo residual de índice 3. Não é promovida a conclusão incondicional.
- O verificador confirma identidades em (mathbb Z[x]/(x^3+x^2-2x-1)) e determinantes inteiros; não calcula (SK_1), índice global da imagem de (K_1) nem coordenadas de torção de uma equivalência celular.

## Bibliografia

As referências listadas na fonte incluem Bass (1968), Bass (1966), Washington, Sehgal e Cohen. A conversão cita apenas entradas já existentes no BibTeX do Volume I (Bass 1966, Washington 1997 e Cohen 1993) para evitar entradas bibliográficas duplicadas ou não conferidas. Bass (1968) e Sehgal (1993) permanecem indicadas na fonte primária e deverão ser adicionadas após conferência editorial dos dados bibliográficos.

## Integração e estado

Capítulo convertido em inglês acadêmico de trabalho e incluído no mestre como capítulo de trabalho. A conversão preserva a distinção entre identidades exatas, coordenadas derivadas da base fundamental do Capítulo 26 e o mapa integral de K-teoria ainda não auditado.

**Estado: CONVERSÃO INTEGRADA — CI/PROVA PENDENTES.**

Ressalvas: AH.854 permanece não homologada; C15 e (Wh(C_{15})) continuam em aberto; as duas classes Bass não são declaradas base integral de (Wh(C_7)); as coordenadas de (	au(f)) para uma equivalência celular específica não foram calculadas; o manuscrito não está submetido.
