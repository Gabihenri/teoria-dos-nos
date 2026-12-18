# AH.7.600 — ordem de crossings ao longo das strands em R3

**Data:** 17/12/2026  
**Escopo:** endurecimento estrutural do certificado sintético R3.  
**Status:** especificação implementada; execução local/CI não confirmada. Não é reconstrução da figura G2.

## 1. Questão investigada

A fixture AH.7.599 registrava os mesmos três pares de strands antes e depois, mas não codificava a ordem em que cada strand encontra seus dois crossings. Essa omissão permitia que duas listas de crossings fossem consideradas equivalentes sem registrar o dado combinatório central que muda no movimento R3.

## 2. Dado adicional

Cada estado agora inclui `crossing_order_by_strand`: para cada strand, uma sequência ordenada dos dois IDs de crossing encontrados ao longo da orientação escolhida.

A validação exige:
- exatamente duas incidências de fronteira por strand;
- um porto de entrada e um de saída por strand;
- exatamente um crossing para cada par de strands;
- IDs de crossing distintos e ordem local referindo-se apenas a crossings incidentes;
- preservação dos seis portos orientados, incluindo sua ordem cíclica declarada;
- preservação da identidade do par de strands, da relação over/under e do sinal orientado em cada crossing correspondente;
- reversão da ordem dos dois crossings ao longo de cada strand entre os estados before/after da fixture R3.

A correspondência de crossings é recuperada pelo par não ordenado de strands, não pelo nome textual do crossing. Assim, renomear `xAB` como `yAB` não altera a identidade matemática do crossing AB nem esconde mudança de sinal ou de over/under.

## 3. Fixture abstrata e testes

A fixture sintética registra:

| Strand | Antes | Depois |
|---|---|---|
| A | AB, AC | AC, AB |
| B | AB, BC | BC, AB |
| C | AC, BC | BC, AC |

Os testes cobrem o caso abstrato válido, ciclo over/under, alteração de porto, sinal inconsistente, ausência de crossing e falha na reversão da ordem ao longo de uma strand.

## 4. Limites e cautelas

Este enriquecimento corrige uma lacuna da representação anterior, mas não transforma o certificado em um verificador geométrico completo.

Em particular:
1. A ordem dos crossings ao longo das strands é um dado combinatório necessário para esta fixture, mas não especifica, por si só, a ordem cíclica dos semiarcos em cada crossing nem a incorporação planar do diagrama.
2. O verificador não demonstra que os dois estados são desenhos planares de um mesmo movimento isotópico local, nem que existe um disco cujo interior contém exatamente a configuração R3.
3. A ordem de altura total é uma hipótese explícita do certificado; não é inferida de pixels ou da figura do artigo.
4. A convenção para o sinal orientado continua sendo dado de entrada. O código verifica sua preservação, mas não o recalcula a partir de vetores tangentes e da convenção de orientação do artigo.
5. Nenhum dado específico dos dois discos extremos de G2 foi preenchido nesta etapa.

Portanto, a fixture testa a coerência de uma descrição combinatória idealizada do R3; não prova a validade de qualquer R3 da demonstração de Carmi–Cohen.

## 5. Artefatos alterados

- `scripts/verify_r3_certificate.py`: acrescenta a ordem dos crossings por strand, correspondência pelo par de strands e consistência dos portos orientados.
- `tests/test_verify_r3_certificate.py`: acrescenta o teste de rejeição de uma ordem que não se inverte.

**Execução:** não confirmada nesta etapa. Não declarar os testes aprovados nem atribuir homologação de CI.

## 6. Próxima obrigação

AH.7.601 deve avançar da abstração para uma especificação de incorporação local: rotação cíclica dos quatro semiarcos em cada crossing, adjacência dos segmentos entre crossings e correspondência explícita das seis extremidades. Somente depois será possível tentar uma fixture planar antes/depois e submetê-la a verificações independentes. A transcrição da prancha G2 deve permanecer separada e usar `unknown` onde a figura não permite leitura segura.
