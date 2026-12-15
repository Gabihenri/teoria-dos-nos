# Etapa 566 — simetrias do código de Gauss: ponto inicial, orientação e espelhamento — 15/12/2026

## Objetivo

Estudar como o código de Gauss assinado do Hopf positivo (Etapa 565) responde a quatro operações distintas: mudança do ponto inicial de leitura, reversão de uma componente, reversão simultânea das duas componentes e reflexão planar.

## 1. Convenções

Mantemos os códigos cíclicos do Hopf:
[
G_1=((X,O,+1),(Y,U,+1)),qquad
G_2=((X,U,+1),(Y,O,+1)).
]
O sinal é o mesmo nas ocorrências over e under de cada cruzamento. Usamos a convenção determinantal da Etapa 368, calibrada pela trança positiva da Etapa 513.

Para um cruzamento entre duas componentes, reverter exatamente uma das duas orientações inverte o determinante dos vetores tangentes e, portanto, o sinal do cruzamento. Reverter ambas mantém o determinante. Uma reflexão planar inverte a orientação do plano e troca todos os sinais, sem alterar a ordem de percurso nem a marcação over/under.

## 2. Mudança do ponto inicial

O código de Gauss de uma componente é cíclico. Uma mudança de ponto inicial apenas aplica uma rotação cíclica à palavra. O verificador enumera todas as rotações possíveis nos dois códigos e confirma que a forma canônica cíclica e o número de ligação permanecem:
[
operatorname{lk}(K_1,K_2)=+1.
]

## 3. Reversão de orientação

**Somente (K_1):** a ordem de percurso de (K_1) é invertida; os sinais de ambos os cruzamentos intercomponentes mudam. A palavra de (K_2) mantém sua ordem, mas recebe os mesmos sinais atualizados, pois o sinal pertence ao cruzamento, não a uma ocorrência isolada. Logo:
[
operatorname{lk}(-K_1,K_2)=-1.
]

**Ambas as componentes:** cada cruzamento tem as duas ramas revertidas. Os sinais permanecem positivos e:
[
operatorname{lk}(-K_1,-K_2)=+1.
]
As duas palavras têm suas ordens de percurso invertidas.

## 4. Reflexão planar

A reflexão troca a orientação do plano de projeção. Mantendo as orientações das componentes e a relação over/under:
[
s'(C)=-s(C)
]
para todo cruzamento. Portanto:
[
operatorname{lk}(K_1^*,K_2^*)=-1.
]
As ordens dos encontros e as marcas O/U permanecem inalteradas.

## 5. Reversão de uma componente não é reflexão

As duas operações podem produzir o mesmo sinal algébrico do número de ligação para o Hopf positivo, mas agem diferentemente nos dados:
- reversão de (K_1): inverte a ordem de percurso apenas em (K_1);
- reflexão: mantém a ordem de percurso de ambas e inverte todos os sinais.

O verificador registra e compara essas ações separadamente. Isso evita identificar indevidamente orientação de componentes com orientação do plano.

## 6. Verificações

O script `scripts/hopf_gauss_symmetries_stage566.py` testa:
1. invariância sob todas as rotações cíclicas dos códigos;
2. reversão de uma componente e inversão do número de ligação;
3. reversão simultânea e preservação do número de ligação;
4. reflexão e inversão de todos os sinais;
5. preservação das marcas O/U na reflexão;
6. distinção estrutural entre reversão de uma componente e reflexão.

O certificado JSON guarda os códigos transformados e os resultados. A CI confere os valores centrais.

## 7. Limites

- O estudo computacional usa o Hopf, com dois cruzamentos intercomponentes; não exercita separadamente cruzamentos próprios de uma mesma componente.
- As leis de transformação são aplicadas sob a convenção determinantal explicitada; convenções alternativas de sinal exigem conversão consistente.
- O teste não decide se um enlace arbitrário é isotópico ao seu espelho.
- A coincidência de números de ligação não classifica enlaces em geral.

## Conclusão

Para o Hopf positivo, a mudança do ponto inicial é apenas uma mudança de representação. Reverter uma componente muda o sinal do número de ligação; reverter ambas o preserva; refletir o diagrama inverte todos os sinais sem inverter os percursos orientados. As operações ficam formalmente separadas no certificado.

## Próxima etapa

Etapa 567: ampliar a auditoria para cruzamentos próprios e enlaces com mais de duas componentes, verificando a regra de transformação dos sinais por incidência de ramos e a matriz completa de números de ligação sob reversões parciais e reflexão.

## Homologação

CI aprovada: execução `49629571116`, job `verify` concluído com `success`. O verificador e a checagem independente do certificado JSON passaram. Uma primeira execução revelou uma asserção excessiva sobre a ordem da componente não revertida; a condição foi corrigida e a execução subsequente passou.
