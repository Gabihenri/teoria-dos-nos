# Etapa 583-CZ.3-AH.7.495 — condição exata de injetividade da codificação radix

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Motivação
A AH.494 mediu tamanhos de serialização e utilizou a decodificação radix. A AH.492 reporta os limites observados \(\max x=9\), \(\max y=9\), com base \(B=10\). Esta etapa explicita a hipótese matemática que torna a codificação reversível e identifica o que falha fora dela.

## Questão
Quais condições sobre o domínio garantem que \((x,y)\mapsto x+By\) seja injetiva?

## Proposição
Para inteiros não negativos e base inteira positiva \(B\), a codificação é injetiva no domínio \(0\le x<B\). A decodificação é o par resto-quociente da divisão euclidiana.

## Demonstração
Se \(x_1+By_1=x_2+By_2\), então
\[
x_1-x_2=B(y_2-y_1).
\]
Como \(0\le x_1,x_2<B\), temos \(|x_1-x_2|<B\). O único múltiplo de \(B\) nesse intervalo é zero. Portanto \(x_1=x_2\) e, em seguida, \(y_1=y_2\). A divisão euclidiana fornece a fórmula inversa.

A hipótese é necessária para o domínio irrestrito: \((B,0)\) e \((0,1)\) colidem. Para um domínio finito limitado por \(x\le M_x\), a escolha \(B=M_x+1\) é suficiente.

## Aplicação e verificação
A aplicação aos dados deve confirmar que o censo completo preserva \(0\le x\le9\), \(0\le y\le9\), que a base é registrada no formato e que não há colisões entre classes após considerar a assinatura de classe. A prova abstrata não substitui essa conferência do artefato.

## Homologação computacional

- Workflow: [50125199968](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50125199968) — concluído com sucesso.
- Job `radix-domain`: verificador, resumo, publicação do artefato e testes unitários concluídos com sucesso.
- Artefato: `ah495-radix-domain`, ID `17148817763`, SHA-256 `192b4f536d0e51155d10ff048a208c1e30d75992d5387f0104bd6754893cad87`.

## Estado
Proposição demonstrada analiticamente e aplicação ao censo AH.492 verificada computacionalmente. Homologação restrita ao domínio e aos testes registrados; não implica invariância topológica ou compressão universal.

## Limites
O resultado trata de codificação de pares inteiros. Não demonstra invariância topológica, equivalência de nós ou compressão universal. A economia de bytes AH.494 permanece específica aos esquemas e dados medidos.
