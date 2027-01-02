# Auditoria editorial — síntese LaTeX do Capítulo 30

Data: 02/01/2027  
Fonte técnica: `docs/pesquisa/30-colagem-integral-fronteira-c15.md` (seções 30.1–30.336; 4.500+ linhas)  
Estado AH transversal conferido: `indice-mestre.md` e diário AH.7.886.

## Decisão editorial

Não converter o documento técnico integral. Criada uma síntese de livro em `latex/volume-I/chapters/ch30-integral-c15-gluing-synthesis.tex`, com referências de retorno ao acervo técnico. O capítulo está integrado ao mestre após o Capítulo 29 como trabalho editorial.

## Conteúdo e classificação

### Demonstrado no escopo algébrico declarado
- O cálculo da imagem externa e a fronteira de ordem 2 no modelo de pullback descrito, com a inclusão superior fechada na análise corrigida que usa `lambda=1-zeta_15`.
- A classe da unidade residual candidata (F_3^{(4)}) tem ordem infinita em (Wh(C_{15})), pelo determinante e pelo teorema de Higman, sob as hipóteses explicitadas no registro.
- A fórmula de posto usada no dossiê dá (operatorname{rank}Wh(C_{15})=4); a base integral e coordenadas completas da classe não estão encerradas.

### Verificado computacionalmente
- Identidades em corpos finitos, ordens, reduções, relações matriciais e enumerações finitas descritas nos respectivos verificadores.
- AH.7.829 / seção 30.335: quatro classes com multiplicidade 256 cada, somente para M2/M3, k=1 e janela (|U_{ij}|leq2). As conclusões antigas baseadas em (U_sU_r^{-1}) foram retiradas; a relação correta usa (X=U_sU_r).
- AH.7.886: CI 53229141457 aprovada; 108 tempos algébricos e 217 células abertas; um cruzamento projetado único por par A–B, A–C, B–C em cada célula e cinco eventos mediados por vértices. É certificado estrito de contagem projetada.

### Condicional
- A passagem dos cálculos do pullback auxiliar para a torção da colagem geométrica original exige identificação dos complexos celulares, mapa e bases.
- A leitura da fronteira em (K_0(R)) não é uma identificação automática com torção de Whitehead.

### Em aberto
- Identificação da colagem geométrica original C15 com os modelos auxiliares.
- Construção e auditoria do mapa celular correspondente e cálculo da sua torção.
- Base integral totalmente auditada e coordenadas integrais completas da classe residual.
- AH.854 permanece NÃO HOMOLOGADA. AH.886 não a substitui nem certifica over/under nos instantes críticos ou isotopia ambiente.

## Referências cruzadas ao acervo

A síntese remete a seções 30.1–30.336, com ênfase em 30.3–30.6, 30.9–30.25, 30.301.a–30.302.b e 30.329–30.336. A etapa AH.886 é referenciada em seu diário e em `indice-mestre.md`.

## Limites editoriais

O capítulo é síntese de trabalho, não substitui o documento técnico, não reivindica originalidade, não conclui a torção da colagem original e não está liberado para submissão.
