# Etapa 583-CZ.3-AH.7.400 — redução global explícita por Tietze e base inversa

**Data:** 17/12/2026  
**Branch:** `main`  
**Base:** AH.394, AH.399

## Objetivo

Reduzir a apresentação global comprimida de AH.399 — dez geradores e cinco relatores — a uma apresentação livre de cinco geradores, com mapas explícitos nos dois sentidos para a base celular global (F_5).

## Apresentação inicial

Na ordem
[
(g_1,ldots,g_{10}) =
(p_{0,1},p_{0,2},p_{1,1},p_{1,2},
p_{2,1},p_{2,2},p_{3,1},p_{3,2},t_1,t_2),
]
os cinco relatores assinados verificados em AH.399 são:
[
egin{aligned}
r_0&=g_1^{-1}g_3,\
r_1&=g_9g_4^{-1}g_9^{-1}g_5,\
r_2&=g_6^{-1}g_2,\
r_3&=g_1g_2^{-1}g_7,\
r_4&=g_{10}g_3g_4^{-1}g_{10}^{-1}g_8.
end{aligned}
]

## Cinco eliminações unitárias de Tietze

Cada relator contém um gerador que ocorre uma única vez com expoente (+1) ou (-1). As substituições explícitas são:
[
egin{aligned}
g_3&=g_1,\
g_5&=g_9g_4g_9^{-1},\
g_6&=g_2,\
g_7&=g_2g_1^{-1},\
g_8&=g_{10}g_4g_1^{-1}g_{10}^{-1}.
end{aligned}
]
Após as cinco eliminações, não resta nenhum relator. Sobrevivem:
[
(g_1,g_2,g_4,g_9,g_{10})
=(p_{0,1},p_{0,2},p_{1,2},t_1,t_2).
]
Logo, a apresentação reduzida é o grupo livre (F_5).

## Mapa para a base celular e inversa explícita

As imagens dos cinco geradores sobreviventes na base celular (x_1,ldots,x_5) são:
[
egin{aligned}
p_{0,1}&longmapsto x_1,\
p_{0,2}&longmapsto x_2,\
p_{1,2}&longmapsto x_3,\
t_1&longmapsto x_4^{-1},\
t_2&longmapsto x_5.
end{aligned}
]
Essas imagens formam uma base livre de (F_5). O mapa inverso é:
[
egin{aligned}
x_1&longmapsto p_{0,1},\
x_2&longmapsto p_{0,2},\
x_3&longmapsto p_{1,2},\
x_4&longmapsto t_1^{-1},\
x_5&longmapsto t_2.
end{aligned}
]
As duas composições foram verificadas como identidade em cada um dos cinco geradores.

Também foi verificado que a substituição dos dez geradores da apresentação de AH.399 pelas palavras nos cinco sobreviventes recupera exatamente todas as dez imagens celulares registradas em AH.399.

## Conclusão

Para a fixture fixa de quatro pares de calças e cinco colagens de AH.386, a apresentação global de dez geradores e cinco relatores admite cinco eliminações unitárias explícitas e se reduz a (F_5). O isomorfismo com o grupo celular (F_5) agora possui mapa inverso explícito e verificação bilateral direta, sem depender apenas do argumento de Hopficidade.

## Escopo e limitações

O certificado utiliza as escolhas canônicas de árvores e parametrizações herdadas de AH.394 e AH.399. Não generaliza automaticamente para outros grafos, outras colagens ou outras escolhas de árvores. A equivalência é algébrica e topológica para a fixture especificada.

## Arquivos

- `scripts/verify_stage583cz3ah7_400_explicit_global_tietze_basis.py`
- `scripts/tests/test_stage583cz3ah7_400_explicit_global_tietze_basis.py`
- `.github/workflows/verify-stage583cz3ah7-400.yml`

## CI

[AH.400 — execução 50064344333](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50064344333): sucesso; verificador principal e quatro testes aprovados.

A primeira execução, 50064237993, falhou por erro de indexação na composição do mapa inverso; o alfabeto da base sobrevivente foi corrigido e a execução posterior passou. A falha inicial permanece no histórico.

**AH.400 homologada** para a apresentação global comprimida de AH.399.
