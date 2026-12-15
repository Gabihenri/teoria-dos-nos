# Etapa 567 — orientação e reflexão em enlaces multicomponentes — 15/12/2026

## Objetivo
Estender as leis da Etapa 566 à matriz de ligação de quatro componentes da Etapa 366 e ao subenlace Borromeano de três componentes com código assinado da Etapa 368. Incluímos um controle local de cruzamento próprio para distinguir incidência intercomponentes de incidência de duas ramas na mesma componente.

## 1. Matriz de referência
Na ordem (L1,L2,L3,A), a matriz certificada é
\[
\Lambda=\begin{pmatrix}0&0&0&1\\0&0&0&1\\0&0&0&1\\1&1&1&0\end{pmatrix}.
\]
O bloco Borromeano de três componentes é nulo: lk(L1,L2)=lk(L1,L3)=lk(L2,L3)=0, em acordo com o código de Gauss da Etapa 368.

## 2. Reversões independentes
Para e_i em {+1,-1}, ponha D=diag(e_1,...,e_n). A ação é
\[
\boxed{\Lambda'=D\Lambda D},\qquad lk'(K_i,K_j)=e_i e_j lk(K_i,K_j).
\]
O verificador enumera todas as 2^4=16 escolhas para as quatro componentes e confere cada entrada, simetria e diagonal nula. No bloco Borromeano, as oito escolhas de orientação mantêm a matriz nula.

## 3. Reflexão
Mantendo as orientações e refletindo o plano, todos os sinais de cruzamento mudam:
\[
\boxed{\Lambda_{espelho}=-\Lambda}.
\]
O vetor de ligação com A passa de (1,1,1) a (-1,-1,-1); o bloco Borromeano nulo permanece nulo.

## 4. Cruzamentos próprios
Um cruzamento próprio de K tem duas ramas em K. Reverter K reverte ambas, produzindo dois fatores -1 no determinante; o sinal do cruzamento é preservado. A reflexão planar, por sua vez, troca o sinal. O controle sintético usa incidência [K,K]: reversão mantém +1 e reflexão leva +1 a -1. A incidência é armazenada como lista de ramas, não como conjunto de componentes.

## 5. Verificações
O script scripts/multicomponent_gauss_orientation_stage567.py lê os certificados anteriores, recalcula os três números de ligação Borromeanos, enumera as 16 matrizes orientadas, testa a reflexão e verifica a paridade de ramos do cruzamento próprio.

## 6. Limites
- A matriz de quatro componentes vem do certificado homológico da Etapa 366; o código da Etapa 368 cobre apenas as três componentes Borromeanas, não o eixo A.
- O cruzamento próprio é controle local sintético, não reconstrução geométrica de um kink Borromeano.
- A matriz de ligação não classifica enlaces até isotopia ambiente.
- Não há parser geral de códigos de Gauss nem decisor de equivalência por Reidemeister.

## Conclusão
Reversões independentes atuam por congruência DΛD; reflexão planar atua por -Λ. Em cruzamentos próprios, a reversão da componente preserva o sinal porque ambas as ramas são invertidas.

## Próxima etapa
Etapa 568: compatibilidade entre ação de orientação, sinais de Gauss e ação cíclica de deck C3, separando escolhas de orientação que preservam a simetria das que a quebram.

## Homologação
CI aprovada: execução `49630103714`, job `verify` concluído com `success`; tanto o verificador Python quanto a checagem independente do certificado JSON passaram. A primeira execução detectou que o fixture de cruzamento próprio precisava registrar duas ramas na mesma componente (`[K,K]`), e a incidência foi corrigida antes da homologação.
