# AH.7.790-C15 — relações de Coxeter e seção integral de S4

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53135972412, job verify, etapa Verify full S4 Coxeter lift relations.

## Resultado

Usamos a apresentação de Coxeter
\[
S_4=\langle s_1,s_2,s_3\mid
s_i^2=1,\ (s_1s_2)^3=(s_2s_3)^3=1,\ s_1s_3=s_3s_1\rangle,
\]
com s1=(12), s2=(23), s3=(34). Para cada modelo M1 com
1≤k≤8 e M2/M3 com 2≤k≤8, construímos levantamentos integrais
dos três geradores no grupo auxiliar N_v.

Para cada gerador há exatamente 16 levantamentos entre os mapas
centrais integrais e twists enumerados que satisfazem s_i²=1.
As contagens de pares que satisfazem as relações são:
- (s1s2)^3=1: 128/256;
- (s2s3)^3=1: 128/256;
- s1s3=s3s1: 128/256.

Em cada um dos 21 casos, existem exatamente 512 triplas
simultâneas que satisfazem todas as relações de Coxeter.
Como as imagens dos três levantamentos no quociente são os
geradores s1,s2,s3, a aplicação induzida S4→Aut(N_v) é uma
seção do mapa Aut(N_v)→G≅S4. Portanto, a extensão integral
sobre o quociente finito S4 **cinde nos modelos auxiliares e
nos valores de k testados**.

## Auditoria do verificador

A primeira versão do verificador comparou incorretamente
s1s3 e s3s1 com a identidade, em vez de compará-los entre si.
Essa versão não é usada como evidência. A condição foi corrigida
para igualdade dos dois mapas e a CI final 53135972412 executou
o verificador corrigido com sucesso. A execução final inclui
21 casos e as contagens acima.

## Alcance e limites

O resultado prova cisão da extensão de automorfismos dos modelos
auxiliares codificados: M1, 1≤k≤8; M2 e M3, 2≤k≤8. Não prova
automaticamente a cisão de extensões associadas à colagem
topológica original C15, pois ainda falta demonstrar a identificação
do complexo/grupo original com esses modelos.

Também não determina a classe de Whitehead Wh(C15). A classe de
Whitehead do problema topológico original permanece em aberto.

Verificador: verificadores/ah7790_c15_full_s4_coxeter_lifts.py.
Workflow: .github/workflows/ah7790-c15-full-s4-coxeter-lifts.yml.
