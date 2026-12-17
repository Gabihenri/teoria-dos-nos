# Etapa 583-CZ.3-AH.7.502 — limite informacional condicional por órbitas

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`

## Questão
Quantas multiplicidades independentes são necessárias depois de impor a simetria de reversão AH.500 e usar a codificação AH.501?

## Formulação
Com suporte e metadados de classe conhecidos, cada órbita de coordenadas sob ((x,y)\leftrightarrow(y,x)) contribui com uma multiplicidade. Nas classes fixas, guarda-se uma por órbita; nos representantes dos pares, guarda-se cada coordenada do representante.

Se (N) multiplicidades puderem variar independentemente em um alfabeto de (q) valores, qualquer código binário injetivo de largura fixa exige pelo menos (lceil N\log_2 q\rceil) bits.

## Hipótese a testar
A contagem estrutural deve coincidir com os 183 escalares registrados por AH.501. A independência das multiplicidades é hipótese do limite, não fato demonstrado pelo censo.

## Arquivos
- Protocolo: `fundamentals/protocol-orbit-information-bound.md`
- Verificador: `scripts/verify_stage583cz3ah7_502_orbit_information_bound.py`
- Testes: `scripts/tests/test_stage583cz3ah7_502_orbit_information_bound.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-502.yml`

## Limites
Limite condicional para o modelo de representação com suporte conhecido. Não prova optimalidade para o arquivo concreto nem constitui invariante topológico.
