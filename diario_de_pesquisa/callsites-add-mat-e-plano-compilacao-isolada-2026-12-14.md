# Revisão dos call sites de add_mat e decisão de integração template — 2026-12-14

## Escopo

Inspeção estática adicional de `Complex.cpp`, `Curves.cpp`, `Curves.h` e `makefile` no upstream `cbz20/khtpp`. Nenhum arquivo upstream foi alterado; não houve compilação.

## 1. Call sites de add_mat

A implementação histórica de `Complex<BNObj,BNMor,Coeff>::to_precurve()`, atualmente dentro de comentário em `Complex.cpp`, chama `precurve.add_mat()` em três situações:
- seta de crossover iniciada em `join_end`, terminando em `current`;
- seta de crossover que termina em `join_start`, iniciando em `current`;
- loop de passagem, com `start=end=obj2index[join_start]`.

Em todos os três call sites, os argumentos de início e fim são expressões `obj2index[...]` de um vetor local não-const. Portanto, são lvalues mutáveis e podem vincular-se tanto a `size_t&` quanto a `const size_t&`.

A declaração no cabeçalho usa `size_t&`; a definição em `Curves.cpp` usa `const size_t&`. Isso é uma divergência real entre declaração e definição. Não é possível concluir apenas da inspeção que o autor pretendia alterar o cabeçalho: como os call sites aceitam ambas, a intenção deve ser decidida por consistência de API. Como a implementação não modifica `start` nem `end`, a assinatura `const size_t&` é semanticamente mais adequada, mas isso permanece proposta de correção experimental, não alteração upstream.

## 2. O código de conversão permanece integralmente desativado

A função `to_precurve()` está dentro de comentário em `Complex.cpp`; a declaração correspondente em `Complex.h) também está comentada. Assim, a divergência de assinatura não demonstra falha no executável padrão atual. Ela é um bloqueio para reativar/compilar a rota de conversão.

## 3. Estratégia mínima para protótipo independente

Para um teste isolado de `Precurve<Z_mod<3>>), a estratégia mais direta é criar uma única unidade de tradução experimental que inclua `Curves.h` e, ao final, inclua as definições de `Curves.cpp` (ou uma cópia experimental do conteúdo). Isso disponibiliza as definições template para a instanciação no mesmo translation unit.

Essa estratégia exige cautela: `Curves.cpp` também define métodos não-template, como os de `HalfgenID` e `Halfgen`. Logo, o arquivo incluído deve aparecer em exatamente uma unidade de tradução do executável experimental, sob pena de múltiplas definições.

Alternativa mais organizada: manter `Curves.cpp` como unidade separada e acrescentar instanciações explícitas de `ArcN<Z_mod<3>>`, `DoubleArrow<Z_mod<3>>) e `Precurve<Z_mod<3>>), além de resolver os métodos não-template e as dependências. Essa alternativa exige inventário completo das especializações necessárias; não basta adicionar `Curves.o` ao Makefile.

## 4. Consequência para o teste

Ordem recomendada:
1. preparar cópia experimental isolada;
2. compilar uma unidade mínima que inclua as definições template, capturando o primeiro diagnóstico real;
3. testar a divergência de `add_mat()` como erro de declaração/definição, sem alterar upstream;
4. aplicar apenas na cópia a assinatura `const size_t&` em ambas as posições e repetir;
5. somente depois executar fixture mínima sem `sort()`, `LPUdecompose()` ou `to_svg()`.

A fixture histórica `curve 2` permanece candidata posterior a regressão; não é necessária para diagnosticar a compilação mínima.

## 5. Limitações

- Nenhuma compilação foi executada.
- A rede do ambiente de trabalho anteriormente falhou ao resolver `github.com`; a inspeção atual foi feita pelos arquivos disponibilizados pelo conector.
- Não foi verificada a compatibilidade binária nem o comportamento geométrico da precurva.
- Não foi feita alteração no repositório upstream `cbz20/khtpp`.

## Fontes

- https://github.com/cbz20/khtpp/blob/main/sources/modules/Complex.cpp
- https://github.com/cbz20/khtpp/blob/main/sources/modules/Curves.cpp
- https://github.com/cbz20/khtpp/blob/main/sources/headers/Curves.h
- https://github.com/cbz20/khtpp/blob/main/makefile

## Conclusão

Os call sites confirmam que os argumentos de `add_mat` são lvalues mutáveis, mas não esclarecem a intenção da API. Como a implementação não os altera, a assinatura constante é a correção experimental mais coerente. O verdadeiro próximo experimento é compilar uma unidade mínima com as definições template presentes no mesmo translation unit, e só então observar os diagnósticos concretos.
