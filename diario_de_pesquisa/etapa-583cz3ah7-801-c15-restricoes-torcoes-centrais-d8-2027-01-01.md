# AH.7.801-C15 — restrições dos twists centrais em D8

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53141033606, job verify, etapa Verify central twist constraints.

## Resultado

Fixamos U_r=U_s=T, com T=[[1,0],[1,1]], isto é,
X=U_sU_r=I. Para cada modelo M2/M3, k=1, foram construídos
os 64 levantamentos individuais de r e os 64 de s, variando
τ_r,τ_s∈F₂⁶. Foram testados todos os 4096 pares.

**Resultado:** nenhum dos 4096 pares satisfaz SRSR=1, em M2
ou M3. Logo, para esse par específico de blocos livres, as
correções de twist central não conseguem reparar a relação
D8. A obstrução é independente da escolha dos 12 bits de
twist dentro dessa fibra.

CI 53141033606: sucesso, etapa Verify central twist constraints.

## Interpretação

A obstrução não demonstra que não existam seções integrais:
AH.800 permite outras involuções X=U_sU_r e outros U_r.
A conclusão é somente que a fibra X=I, U_r=U_s=T é vazia
depois de impor a relação completa nos blocos finitos e
nos twists centrais.

## Próxima etapa

Testar a reflexão integral explícita da AH.800:
X=[[3,2],[-4,-3]], U_r=T,
U_s=[[1,2],[-1,-3]], e enumerar os 4096 pares de twists.
Isso verificará se a primeira família não trivial de
involuções do bloco livre pode ser completada nos demais
blocos do levantamento integral.

Wh(C15) permanece em aberto; não há decisão sobre a cisão
integral nem identificação com a colagem topológica original.
