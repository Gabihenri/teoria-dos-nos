# Etapa 583-CZ.3-AH.7.383 — comparação entre apresentações geométricas e algébricas

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Pergunta

A apresentação de (pi_1) extraída diretamente do complexo CW quociente coincide, em casos controlados, com a apresentação construída pelo pushout de Seifert–van Kampen (AH.7.382)?

## Método

Para cada colagem por uma única circunferência:

1. AH.7.379 constrói o complexo CW quociente geometricamente.
2. AH.7.381 extrai a apresentação celular do grupo fundamental do quociente.
3. AH.7.382 constrói a apresentação do pushout a partir das apresentações dos operandos e da relação de identificação da fronteira.
4. Um redutor aplica apenas eliminações elementares de Tietze: se um gerador aparece exatamente uma vez, com expoente (+1) ou (-1), em um relator, esse gerador pode ser isolado e substituído nos demais relatores.
5. As apresentações reduzidas são comparadas por contagem de geradores/relatores, palavras cíclicas normalizadas e posto da abelianização racional.

A substituição segue a regra de uma relação (U x V=1): (x=U^{-1}V^{-1}); para (U x^{-1}V=1): (x=VU). A substituição é feita em palavras livres, com redução de inversos adjacentes.

## Resultados esperados e fixtures

- **Disco + disco:** o quociente é uma esfera e ambas as apresentações reduzem ao grupo trivial.
- **Anel + disco:** o quociente é um disco; a relação de fronteira mata o gerador cíclico.
- **Anel + anel por uma fronteira:** o quociente é um anel; permanece um gerador livre.

A função `compare_single_boundary_gluing` compara as duas rotas para esses três fixtures. O verificador exige coincidência das assinaturas reduzidas, não apenas igualdade de (b_1).

## Alcance matemático

Cada eliminação usada é uma transformação de Tietze válida, portanto preserva o grupo apresentado. Assim, quando as assinaturas reduzidas coincidem, há evidência algorítmica forte de que as duas apresentações chegam à mesma forma por essa sequência específica de eliminações e normalizações.

**Não se afirma** que toda apresentação equivalente possa ser reduzida por esse procedimento à mesma forma. O algoritmo não é completo para equivalência de apresentações: não implementa todas as transformações de Tietze, não resolve o problema da palavra e não decide isomorfismo geral de grupos.

A comparação está limitada a colagens finitas de superfícies poligonais conexas por uma única componente circular, nos fixtures listados.

## Testes

- Comparação disco–disco.
- Comparação anel–disco.
- Comparação anel–anel.
- Preservação do posto abeliano em uma eliminação unitária.
- Não eliminação indevida de gerador que aparece com expoente 2.

## Arquivos

- `scripts/verify_stage583cz3ah7_383_geometric_algebraic_presentation_comparison.py`
- `scripts/tests/test_stage583cz3ah7_383_geometric_algebraic_presentation_comparison.py`
- `.github/workflows/verify-stage583cz3ah7-383.yml`

## Próxima questão

A colagem de duas superfícies ao longo de várias circunferências produz uma estrutura de grafo de espaços. O próximo passo é construir uma apresentação por grupoide ou por grafo de grupos, incluindo caminhos entre componentes da interseção, e compará-la com o complexo CW quociente.


## Homologação

- [CI 50053131318](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50053131318) — sucesso.
- Verificador principal aprovado.
- Cinco testes automatizados aprovados.
- As três comparações geométrico–algébricas produziram assinaturas reduzidas coincidentes.
- A CI anterior identificou que os geradores da apresentação celular são registros com campos, enquanto os da apresentação amalgamada são identificadores textuais. A normalização explícita para identificadores corrigiu a incompatibilidade sem alterar as palavras dos relatores.

**Estado:** AH.7.383 homologada para os três fixtures e para a classe de eliminações de Tietze implementada. Não é um algoritmo geral de equivalência de apresentações.
