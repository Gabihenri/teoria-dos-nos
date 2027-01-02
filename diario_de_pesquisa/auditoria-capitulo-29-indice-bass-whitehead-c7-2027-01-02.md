# Auditoria e conversão LaTeX — Capítulo 29: índice Bass em Wh(C7)

Data: 02/01/2027  
Fonte real localizada pelo índice: `docs/pesquisa/29-indice-bass-whitehead-c7.md`  
LaTeX: `latex/volume-I/chapters/ch29-bass-index-whitehead-c7.tex`

## Proveniência

O caminho foi obtido da entrada do Capítulo 29 em `docs/pesquisa/index.md`. O documento-fonte integral foi lido antes da conversão.

## Auditoria matemática

- O subgrupo residual é (E_0={alpha^aeta^b:a+bequiv0pmod3}), pois (aralpha=areta=2) em (mathbb F_7^	imes), e (2) tem ordem 3.
- A compatibilidade com a componente (mathbb Z^	imes={pm1}) exige (2^{a+b}in{pm1}). Como (langle2angle={1,2,4}) e sua interseção com ({pm1}) é ({1}), resulta (a+bequiv0pmod3).
- O capítulo usa o quadrado de Milnor do Capítulo 28 e (K_2(mathbb F_7)=0) para obter a descrição de (K_1(R)) como núcleo da diferença das reduções.
- A identificação (K_1(O)cong O^	imes) depende do teorema (SK_1(O)=0) para anéis de inteiros. A conversão mantém isso explicitamente como entrada teórica externa, não como resultado do script.
- A aplicação do índice de unidades de Hasse (Q_K=1) é restrita ao campo ciclotômico de condutor primo 7. Não é generalizada a campos abelianos imaginários arbitrários.
- Os vetores Bass ((-3,-3)) e ((0,-6)) são obtidos dos expoentes das normas relativas calculadas no Capítulo 27, divididos por dois sob a decomposição (O^	imes=mu(K)E^+).
- A base de (E_0), (eta_1=alphaeta^{-1}) e (eta_2=eta^3), corresponde aos vetores ((1,-1)), ((0,3)). Na base ((eta_1,eta_2)), os vetores Bass formam a matriz (egin{pmatrix}-3&0\-2&-2end{pmatrix}), com determinante absoluto 6.
- Assim, o índice 6 é um cálculo exato condicionado às identificações teóricas acima. As duas unidades Bass não são declaradas geradoras de todo (Wh(C_7)).

## Bibliografia

A fonte cita Bass–Milnor–Serre, Bass, Weibel, Hasse, Washington e Lang. O BibTeX atual contém Bass (1966) e Washington (1997), mas não contém entradas conferidas para as referências específicas de Bass–Milnor–Serre, Hasse e Lang. Não foram inventadas chaves nem citações BibTeX; a bibliografia completa requer conferência editorial antes de liberação final.

## Estado

**CONVERSÃO INTEGRADA COMO TRABALHO — CI/PROVA PENDENTES.**

Ressalvas: AH.854 permanece não homologada; C15 e (Wh(C_{15})) continuam em aberto; o índice 6 refere-se apenas ao subgrupo gerado pelas duas unidades Bass; a torção de uma equivalência celular específica permanece não calculada; o manuscrito não está submetido.
