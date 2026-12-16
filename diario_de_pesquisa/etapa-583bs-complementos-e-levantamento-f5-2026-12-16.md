# Etapa 583-BS — complementos explícitos e teste de levantamento sobre F5

**Data:** 16/12/2026  
**Base:** Etapa 583-BR, commit documental b69429da7f7857eda5ff825625f010666de9719e.  
**Estado:** implementação publicada; aguardando CI.

## 1. Objetivo

A Etapa BR encontrou \(\sum_{i,j}\dim G_{i,j}=\dim Q=1579\). Aqui testamos uma afirmação mais forte: escolher complementos vetoriais explícitos \(C_{i,j}\) de \(F_{i+1,j}+F_{i,j+1}\) em \(F_{i,j}\), e verificar se a união de suas bases forma uma base de \(Q\).

## 2. Método

Para cada célula, o algoritmo inicia uma base escalonada sobre \(\mathbb F_5\) com as colunas dos dois subespaços sucessores. Em seguida, percorre as colunas de \(F_{i,j}\), selecionando exatamente as que aumentam o posto. Os vetores selecionados constituem um complemento do denominador dentro de \(F_{i,j}\).

Depois, reúne os vetores escolhidos nas 25 células e calcula novamente o posto, agora em \(Q\). O procedimento usa eliminação esparsa exata em \(\mathbb F_5\), com pivôs determinísticos.

## 3. Resultados

As dimensões dos complementos, o número total de vetores selecionados e o posto global serão registrados a partir do certificado gerado pela CI.

## 4. Interpretação e limites

Se o total for 1579 e o posto global também for 1579, os representantes escolhidos formam uma base vetorial de \(Q\). Isso fornece uma decomposição de espaços vetoriais após escolha de complementos, mas não implica que cada complemento seja estável sob \(x\), \(y\), ou sob o grupo \(H\). Portanto, não implica uma decomposição como módulos. Essa distinção será mantida explícita.
