# Auditoria de integração do subsistema Precurve no kht++ — 2026-12-14

## Objetivo

Determinar se as estruturas `Precurve` e `ArcN` estão integradas ao caminho normal de compilação do kht++, e quais obstáculos concretos existem antes de escrever um teste isolado. Inspeção remota do repositório upstream `cbz20/khtpp`; nenhum arquivo upstream foi alterado e nenhuma compilação foi executada.

## 1. Descoberta principal: o subsistema não está integrado ao build padrão

O `makefile` lista os objetos:
`aux_svg.o`, `aux_sys.o`, `Coefficients.o`, `BNAlgebra.o`, `Cob.o`, `Chain.o`, `Complex.o`, `Tangles.o`, `Tests.o`.
Não lista `Curves.o), embora exista `sources/modules/Curves.cpp`.

Além disso:
- `sources/main.cpp` deixa `#include "headers/Curves.h"` comentado.
- `sources/headers/Complex.h` deixa `#include "Curves.h"` comentado e a declaração `Precurve<Coeff> to_precurve() const;` comentada.
- `sources/modules/Complex.cpp` contém a implementação inteira de `to_precurve()` dentro de comentário de bloco.
- `sources/headers/computations.h` mantém chamadas a `to_precurve()` comentadas.
- `sources/modules/Tests.cpp` inclui `Tests.h`, mas a função `Test_Precurves` está comentada; a declaração em `Tests.h) e a chamada em `main.cpp` também estão comentadas.
- `Doxyfile` exclui explicitamente `sources/headers/Curves.h` e `sources/modules/Curves.cpp` da documentação Doxygen.

Consequência: não basta descomentar o método `to_precurve()`. Um teste local que use as definições de `Precurve`/ `ArcN` precisará integrar explicitamente as definições de template de `Curves.cpp` ao alvo de compilação, por inclusão controlada ou por uma unidade de compilação/instanciação apropriada. O caminho mais simples para um protótipo experimental é adicionar `Curves.cpp` ao build de uma cópia de trabalho, nunca ao upstream sem autorização.

Fontes:
- makefile: https://github.com/cbz20/khtpp/blob/main/makefile
- main.cpp: https://github.com/cbz20/khtpp/blob/main/sources/main.cpp
- Complex.h: https://github.com/cbz20/khtpp/blob/main/sources/headers/Complex.h
- Complex.cpp: https://github.com/cbz20/khtpp/blob/main/sources/modules/Complex.cpp
- computations.h: https://github.com/cbz20/khtpp/blob/main/sources/headers/computations.h
- Tests.h: https://github.com/cbz20/khtpp/blob/main/sources/headers/Tests.h
- Tests.cpp: https://github.com/cbz20/khtpp/blob/main/sources/modules/Tests.cpp
- Doxyfile: https://github.com/cbz20/khtpp/blob/main/Doxyfile

## 2. O teste estrutural manual tem limitações adicionais

A inspeção de `sources/modules/Curves.cpp` confirmou:

### 2.1 `ArcN::sort()` e `ArcN::LPUdecompose()`
Ambos os métodos têm apenas comentários de intenção e corpo `//TODO`. Não devem ser incluídos como etapa necessária de um primeiro teste de construção ou serialização.

### 2.2 `Precurve::check()`
A rotina percorre somente `arcNs[arc_index].left`. Para cada gerador esquerdo, confere:
- `halfgenID.arc` com o índice do arco;
- `halfgenID.index` com a posição no vetor;
- `halfgenID.side == 0`;
- reciprocidade do vínculo, quando `joinlength != 0).

Ela não verifica explicitamente:
- os vetores `right`;
- que `X` tenha o tamanho correto e seja uma permutação bijetiva;
- índices `from/to` das entradas de `mat_left` e `mat_right`;
- consistência entre os dados das matrizes e os vínculos;
- correção geométrica ou equivalência tipo D.

Assim, `check()` é um teste parcial de consistência dos geradores esquerdos, não um certificado integral da estrutura.

### 2.3 `Precurve::size()`
O método declara `int output;` sem inicialização e depois soma os tamanhos dos arcos. Isso introduz comportamento indefinido/não determinístico. Não se deve usar `size()` como oráculo em testes até corrigir esse defeito na cópia experimental.

### 2.4 `Precurve::half_weight())
Há comentários `FIXME` em retornos que dependem de comparação de comprimentos e sinal. Não é adequado usar `weight()` como critério validado de ordenação neste primeiro ensaio.

### 2.5 `to_svg()`
A rotina contém a ressalva `FIXME: check that this is a 3-punctured disk`. Ela pode ser útil como visualização exploratória, mas não deve ser tratada como validação geométrica geral para qualquer entrada.

Fonte central:
- https://github.com/cbz20/khtpp/blob/main/sources/modules/Curves.cpp
- blob consultado nesta auditoria: `c388c2fd0f4c7460b17b2d1972999d809fc1aa75`.

## 3. Plano mínimo de teste revisado

A ordem segura fica:

**Teste 0 — integração de compilação.** Na cópia isolada, acrescentar `Curves.cpp` ao alvo experimental e restaurar os includes necessários. Não mexer no upstream.

**Teste 1 — construção sem ordenação.** Instanciar uma `ArcN<Z_mod<3>>` com vetores vazios ou com um único gerador em cada lado, matrizes vazias e permutação identidade. Conferir apenas serialização e invariantes escritos externamente pelo teste. Não usar `size()`, `weight()`, `sort()` ou `LPUdecompose()`.

**Teste 2 — junção controlada.** Construir dois geradores compatíveis, aplicar `add_join` e conferir os dois vínculos diretamente por meio da representação textual ou de acessores auxiliares adicionados somente na cópia experimental. O teste deve verificar reciprocidade nos dois lados, pois o método atual `check()` só inspeciona o lado esquerdo.

**Teste 3 — matriz controlada.** Adicionar uma entrada por `add_mat` e verificar os índices e o coeficiente, sem invocar ordenação.

**Teste 4 — conversão de complexo mínimo.** Só depois dos testes anteriores, reativar `to_precurve()` na cópia, usar `Z_mod<3>` e um complexo Bar–Natan mínimo com resultado geométrico conhecido independentemente. Conferir o resultado por critérios externos à rotina.

## 4. Estado, limitações e conclusão

- Foi identificado um obstáculo de integração do build: `Curves.cpp` não aparece no conjunto de objetos do `makefile`.
- As referências ao subsistema no caminho principal estão comentadas em vários pontos.
- Foram identificados defeitos/limitações concretos em métodos auxiliares: `size()` sem inicialização, `check()` unilateral, `sort()`/ `LPUdecompose()` não implementados e `half_weight()` com FIXME.
- Não houve clonagem, compilação ou execução, devido à limitação de DNS registrada no relatório anterior.
- Nenhum resultado matemático sobre (s_2(0)), (s_4(0)), equivalência tipo D ou bigraduação foi estabelecido nesta etapa.

A conclusão prática é que o primeiro ensaio deve ser muito mais restrito do que “construir uma precurva e chamar `check()`”. Antes da conversão, é necessário integrar o código de curvas em uma cópia experimental e testar diretamente os dados de ambos os lados, evitando métodos ainda incompletos.
