# Etapa 583-BP — módulo graduado associado à filtração de Loewy

**Data:** 16/12/2026  
**Base:** Etapa 583-BO, commit documental 9f55fc5541f7a03c34f311fa1d7fa8033aa7f614.  
**Estado:** homologada pela CI 49701007361, concluída com sucesso no commit de cálculo 511caad788b6df9646655cfe743d81ceb1e938a3.

## 1. Objetivo

Refinar a descrição da restrição do quociente Fox \(Q\) a \(P=C_5\times C_5\), calculando as imagens dos monômios \(x^iy^j\), onde \(x=a-1\), \(y=b-1\), e as aplicações induzidas entre camadas da filtração de Loewy.

## 2. Objetos calculados

Para \(0\leq i,j\leq5\), calcula-se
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

## 4. Resultados homologados

A CI 49701007361 confirmou as dimensões das imagens monomiais (x^iy^jQ). Linhas indexam (i), colunas indexam (j):

| (i\backslash j) | 0 | 1 | 2 | 3 | 4 | 5 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1579 | 1212 | 909 | 606 | 303 | 0 |
| 1 | 1220 | 928 | 696 | 464 | 232 | 0 |
| 2 | 915 | 696 | 522 | 348 | 174 | 0 |
| 3 | 610 | 464 | 348 | 232 | 116 | 0 |
| 4 | 305 | 232 | 174 | 116 | 58 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 |

Postos das aplicações induzidas entre camadas, (ar x_k,ar y_k:L_k\to L_{k+1}):

| Camada de origem | Dimensão | Posto de (ar x_k) | Posto de (ar y_k) |
|---:|---:|---:|---:|
| (L_0) | 75 | 73 | 71 |
| (L_1) | 144 | 131 | 129 |
| (L_2) | 202 | 189 | 187 |
| (L_3) | 260 | 247 | 245 |
| (L_4) | 318 | 232 | 232 |
| (L_5) | 232 | 174 | 174 |
| (L_6) | 174 | 116 | 116 |
| (L_7) | 116 | 58 | 58 |
| (L_8) | 58 | 0 | 0 |

As duas aplicações de grau um têm postos iguais a zero na última camada, como esperado porque (L_9=0). A tabela revela uma assimetria entre os operadores nas quatro primeiras camadas: o posto de (ar x_k) excede o de (ar y_k) em duas unidades. A partir de (L_4), os postos coincidem.

Foram verificadas (x^5=y^5=0) em 3.158 aplicações a vetores da base e a comutação (xy=yx) em 1.579 vetores. A entrada usada mantém SHA-256 `819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`.

A primeira execução encontrou um erro de faixa no próprio teste: a tabela não incluía os expoentes 5 que eram consultados pelas asserções de nilpotência. A faixa foi corrigida para (0\leq i,j\leq5), e a execução final produziu o certificado completo com sucesso.


## 5. Limites

Os dados descrevem o módulo graduado associado à filtração pelo grau total do ideal \(J=(x,y)\). Não afirmam que \(Q\) admite decomposição direta bigraduada, não classificam todas as extensões e não determinam o radical de Jacobson da álgebra do grupo completo \(S_5\times S_5\). Também não decidem pertencimento ao fecho normal. O certificado JSON foi anexado à execução aprovada. Estudo em andamento; bibliografia preliminar; sem alegações de originalidade ou prioridade.
