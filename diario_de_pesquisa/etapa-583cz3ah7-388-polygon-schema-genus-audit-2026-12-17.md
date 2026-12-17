# Etapa 583-CZ.3-AH.7.388 — auditoria de esquemas poligonais dos relatores

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Questão

Em AH.7.387, a apresentação celular do quociente CW e a apresentação algébrica do grafo de espaços produziram palavras distintas para o único relator. A comparação anterior só permitia rotações cíclicas e inversão do relator. Essa condição é necessária para a mesma palavra com a mesma base, mas não é suficiente para testar equivalência sob mudanças de geradores.

A questão correta é: cada palavra define, por emparelhamento de lados, o esquema poligonal de uma superfície fechada orientável de gênero 3?

## Método

Para cada relator cíclico:
1. verificar que cada gerador ocorre exatamente duas vezes, uma com expoente (+1) e outra com expoente (-1);
2. emparelhar os lados correspondentes com orientação oposta;
3. construir a relação de equivalência nos vértices do polígono;
4. contar classes de vértices (V), pares de lados (E) e faces (F=1);
5. calcular (chi=V-E+F) e, quando orientável, (g=(2-chi)/2).

O verificador implementado está em `scripts/verify_stage583cz3ah7_388_polygon_schema_genus_audit.py`; os testes em `scripts/tests/test_stage583cz3ah7_388_polygon_schema_genus_audit.py`.

## Resultado para AH.7.387

As duas palavras, apesar de distintas, produzem:

| Invariante | Relator geométrico | Relator do grafo de espaços |
|---|---:|---:|
| Classes de vértices | 1 | 1 |
| Pares de lados | 6 | 6 |
| Faces | 1 | 1 |
| Característica de Euler | -4 | -4 |
| Gênero orientável | 3 | 3 |

Logo, ambos os relatores são esquemas poligonais de uma superfície fechada orientável de gênero 3. Pela classificação topológica das superfícies fechadas orientáveis, ambos correspondem à superfície de gênero 3 e, portanto, suas apresentações fundamentais definem grupos isomorfos ao grupo fundamental dessa superfície.

## Correção interpretativa da AH.7.387

A divergência de palavras observada em AH.7.387 não constitui evidência de que as apresentações definem grupos diferentes. A assinatura usada anteriormente era excessivamente rígida: identificava apenas rotações cíclicas e inversão de uma palavra, sem permitir mudanças de base por transformações de Nielsen.

A comparação palavra-a-palavra fica substituída pela auditoria do esquema poligonal para este caso de um relator. A questão de construir uma sequência explícita de transformações de Nielsen entre as palavras permanece aberta e não é necessária para concluir que ambas codificam o grupo fundamental da superfície fechada orientável de gênero 3.

## Estado epistemológico

**Verificado computacionalmente:** as duas palavras satisfazem as condições de emparelhamento orientável, têm uma única classe de vértices, seis pares de lados e (chi=-4).

**Conclusão matemática:** ambas são apresentações poligonais de (pi_1(Sigma_3)), pela classificação das superfícies fechadas orientáveis.

**Não alegado:** o código não fornece uma sequência explícita de transformações de Nielsen, nem um algoritmo geral de equivalência de apresentações.

**Escopo:** as duas apresentações concretas de AH.7.387 e o verificador combinatório implementado nesta etapa.
