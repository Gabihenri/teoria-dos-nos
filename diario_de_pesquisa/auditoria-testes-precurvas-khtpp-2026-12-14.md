# Auditoria dos testes de precurvas no kht++ — 2026-12-14

## Escopo

Inspeção somente de leitura do repositório externo `cbz20/khtpp`, branch `main`. Nenhum arquivo do kht++ foi alterado.

## Resultado confirmado em `sources/modules/Tests.cpp`

- O arquivo tem 986 linhas na versão consultada.
- A função-template `Test_Precurves(const int &details)` aparece aproximadamente nas linhas 754–839.
- Toda a função está delimitada por um bloco de comentário C++ (`/* ... */`), portanto não integra a compilação como teste executável.
- Dentro dela, o primeiro cenário está adicionalmente protegido por `if (false)`; o segundo cenário é o único bloco de exemplo habilitado dentro da função, mas a função inteira permanece comentada.
- O cenário ativo no texto constrói duas vizinhanças `ArcN<Coeff>`, monta uma `Precurve<Coeff>`, chama `check()`, `to_string()`, `to_svg()` e `sort(0/1)`. Isso é um exemplo manual preservado no código, não evidência de teste automatizado executado.
- Não foi encontrada, nesta inspeção, evidência de que `Test_Precurves` seja chamada pelo executável atual.

## Relação com o fluxo de Khovanov

Em `sources/headers/computations.h`, para tangles com quatro extremidades, o fluxo consultado é:

1. `auto cxBNr = cxs.to_BN();`
2. `cxBNr.check();`
3. opcionalmente `cxBNr.clean_up(max_clean_up_iter)` e impressão de `cxBNr`;
4. `auto cxKhr = cxBNr.cone(1);`
5. `cxKhr.clean_up(max_clean_up_iter)`, `cxKhr.check()` e impressão de `cxKhr`.

O comentário experimental no `print` de `cxKhr` adverte que a detecção de curvas e slopes é problemática: componentes racionais podem parecer componentes especiais de comprimento 1. Isso reforça que a saída impressa não substitui uma reconstrução geométrica certificada.

A chamada histórica `cxBN.to_precurve()` também aparece comentada no fluxo. Não há demonstração, nesses trechos, de conversão aplicada ao objeto posterior `cxKhr`.

## Consequências para o estudo de s_2(0) e s_4(0)

1. A cadeia algébrica de 12 geradores e sua bigraduação reconstruída para uma cópia de (s_4(0)) permanecem resultados algébricos independentes desta auditoria.
2. A precurva correspondente a (s_4(0)) ainda não foi validada computacionalmente.
3. A função histórica `to_precurve` não deve ser reativada sem teste de compilação, testes unitários ativos e comparação com um caso geométrico conhecido.
4. O primeiro experimento futuro deve usar um caso pequeno de controle; em seguida, testar a conversão no objeto correto, distinguindo explicitamente `cxBNr` de `cxKhr`.
5. A exigência de coeficientes em um corpo e as hipóteses de simplificação da implementação histórica devem ser verificadas antes de qualquer teste.

## Classificação

- **Confirmado:** `Test_Precurves` está comentada e não é um teste ativo no arquivo consultado.
- **Confirmado:** há um exemplo manual de construção e checagem de precurva dentro dessa função.
- **Confirmado:** o fluxo atual constrói `cxKhr` a partir de `cxBNr.cone(1)` e usa detecção de curvas/slopes marcada como experimental e problemática.
- **Não demonstrado:** que a conversão histórica produza a multicurva de Khovanov de `cxKhr).
- **Não demonstrado:** equivalência geométrica ou bigraduada sob a torção (D_0) para (s_4(0)).

## Fontes de código consultadas

- https://github.com/cbz20/khtpp/blob/main/sources/modules/Tests.cpp
- https://github.com/cbz20/khtpp/blob/main/sources/headers/computations.h
- https://github.com/cbz20/khtpp/blob/main/sources/modules/Complex.cpp
- https://github.com/cbz20/khtpp/blob/main/sources/headers/Complex.h
