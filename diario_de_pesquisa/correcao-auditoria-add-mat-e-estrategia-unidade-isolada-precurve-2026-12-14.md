# Correção de auditoria e estratégia de compilação isolada de Precurve — 2026-12-14

## Escopo

Esta nota corrige uma afirmação de auditoria anterior e registra um avanço na estratégia para testar o subsistema `Precurve` do repositório upstream `cbz20/khtpp`. A inspeção foi feita somente por leitura dos arquivos públicos da branch `main`. Nenhum arquivo upstream foi alterado; nenhuma compilação, linkedição ou execução de teste foi realizada.

## 1. Correção necessária: `add_mat` NÃO apresenta divergência de assinatura

A nota anterior `achado-divergencia-assinatura-add-mat-khtpp-2026-12-14.md` afirmou que a declaração e a definição de `Precurve<Coeff>::add_mat` divergiam quanto à constância de `start` e `end`.

A releitura direta dos arquivos atuais mostra que essa afirmação estava invertida/incorreta:

- Em `sources/headers/Curves.h`, a declaração usa `size_t &start` e `size_t &end`.
- Em `sources/modules/Curves.cpp`, a definição também usa `size_t &start` e `size_t &end`.

Portanto, **não há divergência de assinatura nesse ponto na versão atualmente consultada**. A alegação anterior de que isso bloquearia a compilação deve ser desconsiderada. A proposta de trocar os parâmetros por referências constantes também não é necessária para fazer as assinaturas coincidirem; qualquer mudança de API exigiria justificativa independente.

## 2. Confirmação do escopo do build padrão

O arquivo de build está na raiz como `makefile` (minúsculo). Sua variável `OBJECTS` contém:

```make
OBJECTS = aux_svg.o aux_sys.o Coefficients.o BNAlgebra.o Cob.o Chain.o Complex.o Tangles.o Tests.o
```

Não há `Curves.o`. O alvo `kht++` é linkado a partir de `main.o` e desses objetos. Assim, a ausência de `Curves.cpp` no alvo padrão é uma escolha/estado explícito do build atual. Os problemas encontrados ao reativar Precurve não devem ser descritos como falhas da compilação padrão do programa.

Fonte: `https://github.com/cbz20/khtpp/blob/main/makefile`.

## 3. Bloqueio real remanescente: símbolo SVG sem declaração ativa

Em `sources/modules/Curves.cpp`, o método-template `Precurve<Coeff>::to_svg` chama `svg_small_arrowhead` em vários pontos (por exemplo, linhas próximas de 619–638, 672–679 e 747–838).

Entretanto:

- a declaração de `svg_small_arrowhead` em `sources/headers/aux_svg.h` está comentada;
- sua implementação correspondente em `sources/modules/aux_svg.cpp` também está comentada.

A chamada é um nome não dependente do parâmetro-template. Em C++, a busca desse nome ocorre ao analisar a definição do template; por isso, apenas deixar de instanciar/chamar `to_svg` pode não bastar para compilar o arquivo de implementação: a declaração precisa estar visível durante a análise.

Isto é um bloqueio para compilar `Curves.cpp` como está, não uma prova de falha do alvo padrão, que não inclui esse arquivo.

## 4. Estratégia mínima para uma unidade de teste isolada (ainda não executada)

Uma possibilidade experimental, a validar num ambiente com o repositório disponível, é:

1. Criar um único arquivo de teste fora do repositório upstream, que inclua os cabeçalhos necessários e forneça uma declaração de compatibilidade para `svg_small_arrowhead` antes de incluir `Curves.cpp`.
2. Não fornecer implementação dessa função no primeiro teste e **não instanciar nem chamar** `Precurve<Coeff>::to_svg`. A declaração temporária serviria somente para a análise sintática do corpo do template.
3. Incluir `Curves.cpp` em uma única unidade de tradução, evitando duplicar as definições não-template de `HalfgenID`, `Halfgen`, `diverge` e `weight_to_string`.
4. Instanciar somente os membros necessários ao primeiro teste estrutural, usando `Z_mod<3>`, que possui suporte explícito no código de coeficientes.
5. Começar por construção mínima de `ArcN`/ `Precurve`, inspeção de IDs e reciprocidade de junções via `check()`. Não usar `sort()`, `LPUdecompose()` ou `to_svg()` como oráculos: há TODOs/FIXMEs e limitações já registradas.
6. Só depois de compilar e linkar esse teste mínimo, acrescentar operações adicionais uma por vez.

A declaração temporária de compatibilidade não pode ser confundida com a restauração oficial da API SVG. Se futuramente for necessário testar `to_svg()`, será preciso restaurar uma declaração e uma implementação coerentes, ou redesenhar o desacoplamento da visualização.

## 5. Outros limites que continuam relevantes

- `Precurve::size() const` declara `int output;` sem inicialização antes de acumular os tamanhos. O resultado é indeterminado/tem comportamento indefinido; não usar esse método como base do primeiro teste.
- `ArcN::sort()` e `ArcN::LPUdecompose()` contêm TODOs.
- `Precurve::half_weight()` contém FIXME; `to_svg()` contém FIXME sobre a hipótese de disco com três puncturas.
- `Precurve::check()` verifica apenas parte da estrutura de halfgens e reciprocidade de junções; não certifica matrizes, geometria, equivalência tipo D ou validade topológica completa.
- O antigo `Test_Precurves` continua comentado nas três camadas já identificadas (função, declaração e chamada). A fixture comentada não é um teste aprovado.

## 6. Estado de verificação

| Item | Estado |
|---|---|
| Leitura do `makefile` raiz | Confirmada por inspeção |
| Ausência de `Curves.o` no alvo padrão | Confirmada por inspeção |
| Assinatura de `add_mat` no header e na definição | Coincidente; correção desta auditoria |
| Chamada ativa a `svg_small_arrowhead` em `to_svg` | Confirmada por inspeção |
| Declaração/implementação SVG comentadas | Confirmada por inspeção |
| Unidade isolada proposta | Plano, não implementado |
| Compilação/linkedição | Não realizada |
| Execução de testes | Não realizada |

## Conclusão

O caminho de menor risco é **não corrigir `add_mat`**, pois as assinaturas coincidem na versão consultada. O primeiro teste deve isolar a estrutura combinatória de `Precurve`, contornar apenas a declaração SVG durante a análise do arquivo e evitar instanciar visualização ou métodos incompletos. O próximo avanço verificável será obter um ambiente local do upstream e testar essa unidade mínima; até lá, a estratégia permanece uma hipótese técnica fundamentada em inspeção estática.
