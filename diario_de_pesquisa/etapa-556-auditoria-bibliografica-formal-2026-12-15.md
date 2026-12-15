# Etapa 556 — auditoria bibliográfica e formal do núcleo clássico — 15/12/2026

## Objetivo e método

Conferir a existência e os metadados de fontes primárias para os resultados clássicos efetivamente usados no repositório; distinguir fonte original, prova posterior, texto expositivo e verificação computacional. A auditoria é documental e de escopo: não equivale a uma revisão integral de todos os argumentos matemáticos ou de toda a literatura.

## 1. Fontes primárias conferidas

### Reidemeister, Alexander e Markov

- Kurt Reidemeister, *Knotentheorie* (Springer, 1932), DOI 10.1007/978-3-642-65616-3: fonte histórica para a teoria diagramática.
- J. W. Alexander e G. B. Briggs, “On Types of Knotted Curves”, *Annals of Mathematics* 28 (1926–1927), 562–586, DOI 10.2307/1968399: trabalho histórico de classificação de curvas knotted.
- J. W. Alexander, “A Lemma on Systems of Knotted Curves”, *PNAS* 9 (1923), 93–95: teorema de representação por fechos de tranças.
- A. A. Markov, “Über die freie Äquivalenz der geschlossenen Zöpfe” (1935), pp. 73–78: fonte histórica do teorema de Markov. Birman, *Braids, Links, and Mapping Class Groups* (1974), é referência para uma prova completa publicada.

**Distinção corrigida e importante:** o teorema de Alexander sobre fechos de tranças (1923) não é o mesmo objeto que o polinômio de Alexander, publicado em “Topological Invariants of Knots and Links” (1928).

### Alexander e Fox

- J. W. Alexander, “Topological Invariants of Knots and Links”, *Transactions of the AMS* 30 (1928), 275–306, DOI 10.2307/1989123.
- R. H. Fox, “Free Differential Calculus. I. Derivation in the Free Group Ring”, *Annals of Mathematics* 57 (1953), 547–560, DOI 10.2307/1969736.
- R. H. Fox, “Free Differential Calculus. V. The Alexander Matrices Re-Examined”, *Annals of Mathematics* 71 (1960), 408–422.

Essas fontes fundamentam o contexto do polinômio de Alexander e as derivadas livres usadas para construir matrizes de Fox. A auditoria não afirma que os scripts do projeto implementem todas as variantes de ideais elementares ou de normalização para grupos com torsão na abelianização.

### Jones e Kauffman

- V. F. R. Jones, “A Polynomial Invariant for Knots via von Neumann Algebras”, *Bulletin of the AMS* 12 (1985), 103–111, DOI 10.1090/S0273-0979-1985-15304-2.
- L. H. Kauffman, “State Models and the Jones Polynomial”, *Topology* 26 (1987), 395–407, DOI 10.1016/0040-9383(87)90009-7.

O artigo de Jones dá a construção original; Kauffman fornece o modelo de estados pelo colchete e a normalização por writhe. A convenção do repositório (q=A^{-4}) é consistente com os exemplos já verificados, mas não deve ser comparada sem conversão com fontes que usam (A^4), (t), ou a convenção oposta de cruzamentos.

### Cirurgia toroidal

Louise E. Moser, “Elementary Surgery along a Torus Knot”, *Pacific Journal of Mathematics* 38 (1971), 737–745, DOI 10.2140/pjm.1971.38.737, é a fonte primária para o resultado aplicado na Etapa 553. O artigo explicita o caso de parâmetro zero como soma conexa de dois espaços lenticulares. A correspondência entre parâmetros (L(r,s)) e convenções orientadas deve ser conferida diretamente no texto integral se a orientação dos fatores for relevante.

## 2. Auditoria de escopo das demonstrações

| Núcleo | Estado documental | Ressalva / trabalho restante |
|---|---|---|
| Reidemeister suave | Fontes modernas identificadas: Ozsváth–Stipsicz–Szabó e Queffelec | Conferir hipóteses de genericidade e isotopia relativa aos extremos em cotejo linha a linha antes de publicação |
| Reidemeister PL | Kawauchi, Apêndice A, Teoremas A.3–A.4 | A passagem de disk moves triangulados a diagramas ainda precisa de figuras e decomposição local independente |
| Alexander por Fox | Alexander 1928; Fox 1953 e 1960 | Fixar apresentação, convenção de derivada, abelianização e unidade de Laurent em cada cálculo |
| Jones por tranças | Jones 1985; Markov 1935/Birman 1974 | Separar o teorema de Markov geral das verificações finitas; a prova do traço de Markov deve ficar explícita |
| Jones por estados | Kauffman 1987 | A soma de estados implementada cobre diagramas/fechos codificados pelo programa, não diagramas arbitrários sem parser |
| Cirurgia no trevo | Moser 1971 | Cotejar sinais e orientação dos espaços lenticulares com a convenção periférica antes de publicação |

## 3. Lacunas identificadas

1. **Bibliografia avançada insuficiente:** as Etapas 531–551 tratam de cohomologia de grupos triangulares, automorfismos de orbifolds, classes de extensões centrais e isomorfismos abstratos. A bibliografia atual não contém fontes primárias suficientes para sustentar toda essa cadeia. Nenhum resultado dessa faixa deve ser apresentado como auditado pela literatura nesta etapa.
2. **Prova PL:** a fonte de Kawauchi dá o quadro de equivalências, mas a exposição local autônoma ainda não enumera todos os casos do movimento sobre 2-símplices. Preservar a ressalva existente.
3. **Alexander multivariável:** a expressão dos Borromeanos permanece vinculada à apresentação e convenção de Fox adotadas. A especialização diagonal não pode ser renomeada como polinômio univariável padrão sem definir a normalização de enlaces multicomponentes.
4. **Jones:** a invariância geral depende do teorema de Markov e das identidades gerais do colchete; os scripts são testes de regressão para exemplos e palavras finitas, não provas computacionais universais.
5. **Moser:** a identificação topológica do caso (Delta=0) está referenciada; a notação orientada dos fatores lenticulares precisa de cotejo direto se for usada em um texto que preserve orientação.

## 4. Correções editoriais aplicadas

A bibliografia foi ampliada com as fontes primárias e seus identificadores persistentes. A distinção entre Alexander 1923 (teorema de tranças) e Alexander 1928 (invariante polinomial) foi registrada explicitamente. Também foram separadas a fonte histórica de Markov e a referência de Birman para prova completa publicada.

## 5. Conclusão

O núcleo clássico tem agora uma trilha bibliográfica primária identificável para Reidemeister, tranças/Markov, Alexander/Fox, Jones/Kauffman e cirurgia toroidal. A auditoria não fecha a bibliografia avançada das extensões centrais nem transforma testes computacionais em demonstrações gerais. O estudo permanece em desenvolvimento; não se faz alegação de originalidade, prioridade ou exaustividade.

## Próxima etapa

Etapa 557: auditoria bibliográfica e formal da fibragem de Seifert do complemento do trevo e das cirurgias de Dehn; verificar as convenções periféricas, a fórmula de interseção (Delta=|p-6q|), os invariantes de Euler e as hipóteses dos teoremas de Moser e Seifert.

## Homologação

CI documental aprovada: execução `49623600123`, job `verify` concluído com `success`.


## Homologação final

CI documental aprovada: execução `49623600123`, job `verify` concluído com `success`. O teste confere sete identificadores persistentes e a distinção entre o teorema de tranças de Alexander e o polinômio de Alexander. A CI valida a consistência local dos registros; não faz verificação automática de disponibilidade dos DOI nem substitui a leitura matemática das fontes.
