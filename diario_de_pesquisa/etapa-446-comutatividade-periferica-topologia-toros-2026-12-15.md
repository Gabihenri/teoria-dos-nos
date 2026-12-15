# Etapa 446 — comutatividade periférica derivada da topologia dos toros — 15/12/2026

## Objetivo
Certificar que, para cada uma das três componentes da fronteira do núcleo compacto, o meridiano levantado e o gerador primitivo do núcleo longitudinal comutam como elementos baseados do grupo fundamental do núcleo. A etapa não usa a heurística de Dehn como prova.

## Fundamento matemático
1. A Etapa 422 certifica que cada link de vértice é uma superfície fechada, conexa, orientável e de gênero um: (T_i\cong T^2).
2. A Etapa 434 prova que as classes do levantamento meridiano e do gerador primitivo do núcleo formam uma base integral de (H_1(T_i;\mathbb Z)\cong\mathbb Z^2).
3. Como (\pi_1(T^2)\cong H_1(T^2;\mathbb Z)\cong\mathbb Z^2), a aplicação de abelianização é um isomorfismo. Portanto, os elementos periféricos correspondentes comutam em (\pi_1(T_i)).
4. A Etapa 438 transporta ambos os laços por um mesmo caminho de base até o ponto-base global do núcleo. Conjugação simultânea preserva a comutatividade.
5. A inclusão (T_i\hookrightarrow M) e a marcação global única da Etapa 445 preservam a identidade de comutador.

## Resultados verificados
- CI aprovada: [run 49534830597](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49534830597), job `verify-stage446` (ID `152508307950`).
- Os três comutadores foram reconstruídos exatamente a partir das palavras meridiano/longitude da Etapa 445 sob a mesma marcação global.
- Comprimentos das palavras de comutador: fronteira 1 = 18; fronteira 2 = 30; fronteira 3 = 22.
- Em cada toro, os ciclos formam uma base integral de H1(T_i;Z). Como T_i é homeomorfo a T², seu grupo fundamental é Z² e os dois elementos comutam.
- O transporte dos dois laços usa o mesmo caminho de base para o ponto global 883. A inclusão no núcleo compacto e a isomorfia da marcação global preservam a identidade.
- Conclusão: os três comutadores são triviais no grupo do núcleo compacto e no grupo de Wirtinger sob a marcação global fixa. O resultado não depende da falha do redutor de Dehn em reduzir as palavras.

## O que esta etapa não afirma
- Não fornece ainda uma fatorização explícita dos comutadores como produto de conjugados dos relatores de Wirtinger.
- Não identifica completamente os meridianos das fronteiras 1 e 3 com os geradores nomeados.
- Não identifica as longitudes das fronteiras 2 e 3 com as palavras preferenciais escolhidas.
- Não constrói isotopia ambiente entre o modelo semissimplicial e o diagrama.

**Status:** verificado.
