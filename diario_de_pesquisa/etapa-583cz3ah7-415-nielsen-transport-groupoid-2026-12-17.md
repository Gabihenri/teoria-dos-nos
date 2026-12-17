# Etapa 583-CZ.3-AH.7.415 — grupóide finito de transportes Nielsen

**Data:** 17/12/2026  
**Pré-requisito:** AH.7.414 homologada.

## Pergunta

As oito bases livres canônicas podem ser organizadas como objetos de um grupóide finito de transportes Nielsen, com um mapa explícito para cada par ordenado, inversas exatas e composição independente do caminho intermediário?

## Construção

- Usar o atlas raiz da AH.414.
- Para cada par ((i,j)), definir o transporte pela sequência inversa do caminho raiz-(i), seguida do caminho raiz-(j).
- Verificar replay exato da base (i) para a base (j).
- Verificar o transporte inverso (j	o i).
- Para todos os triplos ((i,j,k)), comparar a composição (T_{jk}circ T_{ij}) com o transporte direto (T_{ik}), por aplicação literal às palavras da base inicial.

## Critério de aprovação

- 8 objetos;
- 64 pares ordenados, incluindo identidades;
- 56 transportes não triviais;
- 64 verificações de ida e volta;
- 512 verificações de composição para todos os triplos.

## Interpretação e limites

Se aprovado, o resultado certifica o grupóide par dos oito objetos canônicos: há um transporte Nielsen explícito e único no nível da ação sobre as bases registradas entre cada par de objetos. Isso não é a totalidade de (mathrm{Aut}(F_5)), nem classifica todas as bases livres de (F_5).

## Arquivos

- `scripts/verify_stage583cz3ah7_415_nielsen_transport_groupoid.py`
- `scripts/tests/test_stage583cz3ah7_415_nielsen_transport_groupoid.py`
- `.github/workflows/verify-stage583cz3ah7-415.yml`

Resultado e CI aguardando execução.
