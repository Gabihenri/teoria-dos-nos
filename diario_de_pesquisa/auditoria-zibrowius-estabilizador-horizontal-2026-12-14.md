# Auditoria do resultado de Claudius Zibrowius e limite para o teste horizontal — 14/12/2026

**Autor do estudo:** Leandro Sabino dos Santos  
**Estado:** fonte primária verificada; consequência para o estabilizador horizontal de \(s_{2n}(0)\) ainda não demonstrada.

## 1. Identificação e verificação da fonte

A referência mencionada como resultado de Claudius é Claudius Zibrowius, *On symmetries of peculiar modules, or \(\delta\)-graded link Floer homology is mutation invariant*, Journal of the European Mathematical Society **25** (2023), 2949–3006, DOI [10.4171/JEMS/1201](https://doi.org/10.4171/JEMS/1201). A página editorial da EMS confirma autoria, periódico, volume, páginas e DOI; o PDF editorial foi consultado diretamente.

O artigo trata de invariantes de tangles de quatro extremidades em Heegaard Floer (HFT), descritos por multicurvas imersas na esfera com quatro punctures. A Definição 1.3 e o Exemplo 1.4 introduzem curvas especiais \(s_n(p/q; i_1,i_2)\), inclusive as duas escolhas de pares de punctures na inclinação horizontal.

## 2. Conteúdo exato do Lema 7.8

O Lema 7.8 afirma que, para duas curvas de mesma inclinação, uma única meia-torção como na Seção 3 preserva a diferença entre suas \(\delta\)-graduações. A prova explica que a torção preserva os geradores nos sítios verticais \(a,c\) e suas \(\delta\)-graduações até um deslocamento global comum. O texto acrescenta que, para curvas de inclinação \(1/0\), a torção não altera as curvas a menos de um deslocamento global de graduação.

**Limite lógico:** o lema é uma afirmação sobre diferença de \(\delta\)-graduações; não afirma que toda curva especial de inclinação \(0/1\) seja fixa por uma torção horizontal. Tampouco fornece a bigraduação de Khovanov. Não se pode iterar o lema como se ele fosse, por si só, um teorema de isotopia de \(s_{2n}(0)\).

## 3. Relação com o problema atual

O teste do repositório é feito para a multicurva de Khovanov \(s_{2n}(0)\) e para \(D=\begin{pmatrix}1&2\\0&1\end{pmatrix}\), cuja ação no recobrimento é a cisalha \((x,y)\mapsto(x+2y,y)\). A matriz fixa a inclinação zero e atua trivialmente em \(\mathbb Z^2/2\mathbb Z^2\), mas esses fatos não demonstram isotopia da curva imersa completa.

O resultado de Zibrowius é um paralelo relevante em HFT e ajuda a controlar diferenças de \(\delta\)-graduação sob meia-torção. Não identifica automaticamente o objeto HFT com a multicurva bigraduada de Khovanov, não determina o deslocamento de graduação de Khovanov e não resolve a ambiguidade de parametrização do estabilizador horizontal.

## 4. Conclusão e próxima verificação

Resultado publicado verificado: existe a invariância da diferença de \(\delta\)-graduações do Lema 7.8, com a ressalva geométrica específica para inclinação \(1/0\). Não foi provado que \(D(s_{2n}(0))\) seja isotópica a \(s_{2n}(0)\), nem que não seja.

Próximo passo: trabalhar diretamente com o levantamento combinatório completo de \(s_2(0)\) na Figura 5(d) de *Cosmetic operations and Khovanov multicurves*, aplicar \(D\) e \(D^{-1}\), e comparar as curvas no quociente puncturado. Somente depois estender o cálculo a \(s_{2n}(0)\) e comparar os geradores nos arcos parametrizadores para a bigraduação. Nenhuma conclusão \(\Delta_D(0)=1\) é adotada.

**Classificação:** fonte primária confirmada; observação teórica auxiliar; questão central em aberto. Estudo em andamento, sem alegação de originalidade ou prioridade; bibliografia preliminar.
