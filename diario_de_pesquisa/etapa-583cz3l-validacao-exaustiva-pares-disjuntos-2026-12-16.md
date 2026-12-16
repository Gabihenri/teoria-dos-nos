# Etapa 583-CZ.3-L — validação exaustiva da identidade de pares disjuntos

**Data:** 16/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**CI:** execução `49737081374`, job `153216652424` — sucesso.

## Objetivo

Fortalecer a verificação da inclusão-exclusão da Etapa 583-CZ.3-F, incluindo explicitamente a exclusão dos vértices internos que coincidem com extremos do outro caminho. A contagem agregada deve coincidir com enumeração direta de pares de caminhos.

## Resultado

O teste executou:
- todos os **65.536 grafos bipartidos 4×4**;
- **900 grafos retangulares aleatórios**, com dimensões e densidades distintas;
- semente fixa 5830312.

A soma de decomposições válidas foi 73.728 na família exaustiva e 361.940 nos casos aleatórios. Em todos os grafos, a contagem por inclusão-exclusão coincidiu com o oráculo direto.

## Condição combinatória

Para cada par de pares de extremos (P=(c_1,r_1)), (Q=(c_2,r_2)), exigem-se os dois lados cruzados e extremos distintos. Antes de contar interseções internas, removem-se de (P) os caminhos cujo vértice interno linha é (r_2) ou cujo vértice interno coluna é (c_2); simetricamente em (Q), removem-se os que usam (r_1) ou (c_1).

Sobre os conjuntos filtrados, a inclusão-exclusão subtrai pares que compartilham vértice interno linha, subtrai os que compartilham vértice interno coluna e soma novamente os que compartilham ambos, pois estes foram subtraídos duas vezes. O oráculo verifica a disjunção de todos os vértices dos dois caminhos diretamente.

## Limites

A validação é exaustiva apenas para grafos 4×4 e aleatória para grafos retangulares pequenos. Não executa o algoritmo nos 40.709 componentes não isolados da base integral, não fornece o total global de pares internamente disjuntos e não conta ciclos (C_8).

**Conclusão:** Etapa 583-CZ.3-L homologada como validação combinatória exaustiva da identidade e das exclusões de extremos em grafos pequenos.
