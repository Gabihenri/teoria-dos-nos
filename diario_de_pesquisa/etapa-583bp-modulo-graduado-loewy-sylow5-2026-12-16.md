# Etapa 583-BP — módulo graduado associado à filtração de Loewy

**Data:** 16/12/2026  
**Base:** Etapa 583-BO, commit documental 9f55fc5541f7a03c34f311fa1d7fa8033aa7f614.  
**Estado:** implementação publicada; resultados numéricos aguardam CI.

## 1. Objetivo

Refinar a descrição da restrição do quociente Fox \(Q\) a \(P=C_5\times C_5\), calculando as imagens dos monômios \(x^iy^j\), onde \(x=a-1\), \(y=b-1\), e as aplicações induzidas entre camadas da filtração de Loewy.

## 2. Objetos calculados

Para \(0\leq i,j<5\), calcula-se
\[
\dim_{\mathbb F_5}(x^iy^jQ).
\]
Esses são subespaços do módulo original, não componentes independentes de uma suposta bigraduação.

Para cada camada
\[
L_k=J^kQ/J^{k+1}Q,
\]
calcula-se o posto das aplicações de grau um induzidas por \(x\) e \(y\):
\[
\bar x_k,\bar y_k:L_k\longrightarrow L_{k+1}.
\]
As imagens são reduzidas módulo \(J^{k+2}Q\), de modo que os postos são invariantes da aplicação entre os quocientes.

## 3. Verificações

A execução reconstrói o módulo a partir da entrada arquivada e verifica:
- a sequência completa de dimensões \(J^kQ\), já homologada em BO;
- as relações \(x^5=y^5=0\) em todos os vetores da base;
- a comutação \(xy=yx\) em todos os vetores;
- a dimensão de cada camada e a compatibilidade dos mapas induzidos.

## 4. Resultados

A tabela de dimensões monomiais e os postos dos mapas induzidos será preenchida após a CI produzir o certificado. Não antecipamos valores.

## 5. Limites

Os dados descrevem o módulo graduado associado à filtração pelo grau total do ideal \(J=(x,y)\). Não afirmam que \(Q\) admite decomposição direta bigraduada, não classificam todas as extensões e não determinam o radical de Jacobson da álgebra do grupo completo \(S_5\times S_5\). Também não decidem pertencimento ao fecho normal. Estudo em andamento; bibliografia preliminar; sem alegações de originalidade ou prioridade.
