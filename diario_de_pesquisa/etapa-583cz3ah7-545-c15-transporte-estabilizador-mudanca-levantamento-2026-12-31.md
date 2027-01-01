# AH.7.545-C15 — transporte do estabilizador por mudanças de levantamento

**Data:** 31/12/2026

## Objetivo

Derivar a ação de AH.530 sobre as coordenadas do grupo interno e explicitar como o estabilizador de uma seção é transportado quando se alteram os levantamentos dos geradores.

## Mudança de coordenadas internas

Considere a apresentação nova com geradores t'_i=z^{r_i}t_i, mantendo z. A aplicação de identificação F_r do grupo com geradores novos para o antigo é
[
F_r(v,k)=(v,k+langle r,vangle)quad (\bmod 2).
]
Como a correção é linear em v e z é central de ordem dois, F_r é um isomorfismo e F_r^{-1}=F_r. Em particular, a projeção vetorial v é preservada; somente a coordenada central muda.

Se S é o estabilizador descrito na apresentação antiga, o estabilizador na apresentação nova é o transporte
[
S'=F_r^{-1}(S).
]
Logo, a imagem de S na rede vetorial e seu subgrupo de resíduos em F2² permanecem os mesmos. A descrição dos elementos com coordenada central, contudo, é transportada pela correção <r,v>.

## Separação da mudança da seção externa

A mudança s'=z^e s, com e em F2, é central e não altera a ação:
[
\operatorname{Inn}(z^e)\circ\varphi=\varphi.
]
Além disso, (z^e s)^2=z^{2e}s^2=s^2. Portanto, a mudança central da seção externa é trivial nos dados (phi,u). Isso não deve ser confundido com uma mudança geral s'=xs, tratada em AH.540–AH.544.

## Relação com a ação paramétrica de AH.530

A regra coordenada F_r explica por que a mudança de levantamento não altera a projeção vetorial do estabilizador, mas pode alterar a coordenada central de cada representante. A fórmula paramétrica para b e q em AH.530 registra simultaneamente a reexpressão de phi e de s² na base de geradores modificada. Assim, o transporte de estabilizadores é uma conjugação por isomorfismo de apresentação, não uma igualdade literal dos subconjuntos coordenados.

## Verificador

O arquivo verificadores/ah7545_c15_stabilizer_transport_lift.py verifica a invertibilidade de F_r, sua involutividade e a preservação da componente vetorial em uma enumeração finita de vetores e levantamentos. A identidade F_r^{-1}=F_r também decorre algebricamente da linearidade da correção sobre F2.

## Classificação

- **Demonstrado estruturalmente:** fórmula do transporte de coordenadas e preservação da projeção vetorial.
- **Verificado computacionalmente:** identidades de F_r na janela finita declarada, sujeito ao CI.
- **Em aberto:** ação completa sobre a parametrização global de todas as extensões; comparação com equivalências fora do ansatz; classificação de H² e classe de Whitehead em C15.

## Próximo passo

AH.546 deve combinar a fórmula de transporte com os padrões de subgrupo efetivamente produzidos por AH.544, obtendo órbitas de estabilizadores sob F2^4 e separando invariantes de órbita de representantes dependentes da apresentação.
