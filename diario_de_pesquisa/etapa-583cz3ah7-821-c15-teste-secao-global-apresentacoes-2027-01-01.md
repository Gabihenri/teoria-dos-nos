# AH.7.821-C15 — teste de seção global pelas relações de apresentação

**Data:** 2027-01-01  
**Estado:** verificador ampliado; CI integral pendente (run 53150165543, job 164587328818).

## Correção metodológica

A primeira versão testava somente o cochain quadrático canônico h₀.
Isso não cobria todos os levantamentos: qualquer solução difere
de h₀ por uma aplicação linear L:V→Z, e há 2¹²=4096 dessas
correções para cada escolha central C. Portanto, a primeira
execução (runs 53149549130 e 53149554088) não permite concluir
sobre existência ou inexistência de seção global.

A versão ampliada enumera todas as 4096 correções lineares
para cada C e cada gerador. A primeira execução ampliada
falhou por erro de indexação da matriz L (run 53149687146);
o índice foi corrigido. O verificador também foi otimizado
para testar identidade nos sete geradores do grupo.

## Critério exato

Para D8 (k=1), testar levantamentos de r,s satisfazendo
r⁴=s²=1 e srs=r⁻¹.
Para S4 (k=2,3), testar levantamentos de s,t satisfazendo
s²=t³=(st)⁴=1.
Como as projeções dos geradores geram G e as relações são
apresentações verificadas, a existência de um par que
satisfaça as relações equivale à existência de seção
homomórfica para o quociente finito examinado.

## Estado da CI

Run 53150165543 está em execução; ainda não há resultado
verificável. Não declarar seção nem obstrução finita até
a execução terminar com logs e conclusão de sucesso.

## Limites

Mesmo uma seção (ou obstrução) nos quocientes finitos de
classe dois não decide automaticamente a cisão integral
1→K→Aut(N_v)→G→1. Wh(C15) permanece não calculado.


## Encerramento metodológico — substituída pela AH.822

A busca bruta da AH.821 não foi usada para concluir sobre
existência ou inexistência de seção. As execuções antigas
permaneceram pendentes por tempo excessivo. A AH.822
substituiu esse método por um sistema afim exato que
considera simultaneamente todas as correções lineares e
foi homologado no run 53151225976. Resultado correto:
existem seções para os quocientes finitos examinados.
