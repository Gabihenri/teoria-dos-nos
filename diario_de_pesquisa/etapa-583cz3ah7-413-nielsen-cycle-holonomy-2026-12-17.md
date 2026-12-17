# Etapa 583-CZ.3-AH.7.413 — holonomia Nielsen nos ciclos fundamentais

**Data:** 17/12/2026  
**Pré-requisitos:** AH.7.410 homologada; AH.7.412 homologada; AH.7.411 com implementação corrigida, ainda sujeita a validação própria.

## Pergunta

As transformações Nielsen canônicas associadas às arestas do grafo de trocas, quando compostas ao longo de cada ciclo fundamental e orientadas corretamente, retornam exatamente à tupla de palavras livres inicial?

## Construção

- A AH.7.411 fornece, para cada aresta orientada, o mapa completo entre tuplas canônicas: levantamento Nielsen da fatoração matricial AH.406 seguido do certificado AH.410.
- A AH.7.412 fornece uma base explícita de onze ciclos fundamentais do grafo não orientado.
- Ao percorrer uma aresta no sentido contrário ao mapa canônico, usa-se a sequência inversa: operações em ordem reversa e inversão do expoente de multiplicações à esquerda/direita.
- Cada ciclo é iniciado na tupla canônica correspondente ao seu primeiro vértice. A composição completa é aplicada a palavras livres reduzidas e comparada exatamente com a tupla inicial.

## Critério de aprovação

São exigidos onze certificados de ciclo fechados e replay exato, com retorno letra por letra à tupla inicial. Uma falha identifica o ciclo e a tupla final divergente.

## Limites

O retorno exato certifica ação trivial sobre as tuplas canônicas registradas para estes ciclos. Não prova, isoladamente, uma apresentação do grupo completo de automorfismos, nem um teorema sobre grupos de classes de mapeamento. A interpretação depende da validade dos mapas canônicos da AH.411.

## Arquivos

- `scripts/verify_stage583cz3ah7_413_nielsen_cycle_holonomy.py`
- `scripts/tests/test_stage583cz3ah7_413_nielsen_cycle_holonomy.py`
- `.github/workflows/verify-stage583cz3ah7-413.yml`

Resultado e CI aguardando execução.

## Primeira execução e correção de integração

A primeira execução do workflow `50068489273` falhou antes de alcançar o teste dos ciclos. O traceback apontou `KeyError: 'candidate_words'` dentro da AH.411: o verificador lia esse campo no registro AH.404, embora os candidatos sejam produzidos pela AH.406. A AH.411 foi corrigida para obter os registros candidatos da saída `AH406.verify()` e validar explicitamente a coincidência das tuplas-alvo canônicas. Também foi acrescentado teste para a exportação dos 18 mapas completos.

A falha não constitui evidência de holonomia não trivial; o teste de ciclos não chegou a ser executado. **A AH.413 permanece não homologada até uma execução posterior completar o verificador e os testes.**

## Resultado homologado

Workflow consolidado `50068793624` concluído com sucesso. O verificador da AH.7.413 passou após a validação da AH.7.411:
- Ciclos fundamentais examinados: **11/11**.
- Composições que retornam exatamente à tupla inicial: **11/11**.
- Total de movimentos Nielsen percorridos nos onze ciclos: **148**.
- Maior comprimento de ciclo em movimentos Nielsen: **21**.
- Testes automatizados conjuntos: **5 passed**.

**Conclusão:** para a base de ciclos fundamentais calculada na AH.412, a composição dos mapas canônicos de aresta, usando sequências inversas exatas quando a aresta é percorrida ao contrário, atua trivialmente sobre a tupla canônica inicial em todos os onze ciclos. Trata-se de uma certificação explícita de relações de ciclo para este grafo finito e estas bases; não é uma apresentação do grupo completo de automorfismos nem um teorema geral de grupos de classes de mapeamento.

A execução de CI `50069079814` foi iniciada posteriormente para revalidar a otimização dos testes com cache por módulo; seu resultado ainda deve ser consultado separadamente.

A revalidação posterior `50069079814` também passou com sucesso após a otimização de cache nos testes. O workflow específico AH.413 `50069079944` também concluiu com sucesso.
