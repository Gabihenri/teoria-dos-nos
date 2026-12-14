# Mapa de linkagem do subsistema Precurve — 2026-12-14

## Escopo

Continuação da auditoria estática de leitura do repositório externo `cbz20/khtpp`. Nenhum arquivo upstream foi alterado. Nenhuma compilação ou linkedição foi executada; o clone local continua indisponível por falha de resolução DNS registrada anteriormente.

## Fontes upstream inspecionadas

- `sources/modules/Curves.cpp`, blob `c388c2fd0f4c7460b17b2d1972999d809fc1aa75`.
- `sources/headers/Curves.h`, blob `eee8acff38b689f508cafd72c7c2ae4df812f6d8`.
- `sources/headers/aux_svg.h`, blob `83bd4bf557a267ea7e4bf8d4c26fdbd067927051`.
- `sources/modules/aux_svg.cpp`, blob `acf834482124406e0f7dd89cb6b78923524058c5`.
- `sources/headers/aux_sys.h`, blob `6300b8b2d15e24223e574609ded5ccbe124af308`.
- `sources/modules/aux_sys.cpp`, blob `605f27629dc75febbb54718d2f6545f4d6f7cf38`.

Links:
- https://github.com/cbz20/khtpp/blob/main/sources/modules/Curves.cpp
- https://github.com/cbz20/khtpp/blob/main/sources/headers/Curves.h
- https://github.com/cbz20/khtpp/blob/main/sources/headers/aux_svg.h
- https://github.com/cbz20/khtpp/blob/main/sources/modules/aux_svg.cpp
- https://github.com/cbz20/khtpp/blob/main/sources/headers/aux_sys.h
- https://github.com/cbz20/khtpp/blob/main/sources/modules/aux_sys.cpp

## Novo bloqueador encontrado: `svg_small_arrowhead`

A análise do arquivo inteiro `Curves.cpp` revelou um bloqueio adicional, independente da divergência de assinatura de `add_mat`:

1. `Curves.cpp` chama `svg_small_arrowhead(...)` em vários pontos da implementação de `Precurve::to_svg()` (por exemplo, na região das linhas 616–678 e em outros trechos posteriores).
2. Em `aux_svg.h`, a declaração de `svg_small_arrowhead` está comentada.
3. Em `aux_svg.cpp`, a implementação correspondente também está inteiramente comentada.
4. Portanto, mesmo após corrigir a assinatura de `add_mat`, a unidade de tradução que inclui `Curves.cpp` não pode ser considerada linkável sem resolver esse símbolo. Uma declaração local isolada apenas faria a compilação passar, mas deixaria referência externa sem definição no link.

Isso demonstra que o caminho de ativação não se reduz a adicionar `Curves.cpp` ao Makefile. É necessário tratar a função SVG: restaurar uma implementação compatível, remover/substituir suas chamadas no código de desenho, ou separar a dependência SVG de forma explícita. A escolha é uma decisão de patch e não foi aplicada.

## Mapa preliminar de dependências

- `Curves.cpp` inclui `Curves.h` e `constants.h`.
- `Curves.h` inclui `aux_sys.h`, `aux_svg.h`, `Coefficients.h`, `BNAlgebra.h` e Eigen SparseCore.
- O arquivo contém definições template (por exemplo, `DoubleArrow<Coeff>`, `ArcN<Coeff>`, `Precurve<Coeff>`) e também a função não-template `weight_to_string`.
- `weight_to_string` chama `coeff_to_string`; métodos template de setas também usam funções de coeficientes, como `coeff_is_0`. A instanciação concreta para `Z_mod<3>` exige os símbolos de coeficientes correspondentes.
- `Precurve::to_svg` depende de funções implementadas em `aux_svg.cpp`, incluindo `svg_line`, `svg_bezier`, `svg_circle`, `svg_text`, `svg_arrowhead`, além de `size_t2Coords`; e depende de `size_t2int`/conversões e `coeff_to_string`.
- `ArcN::to_string`/representações usam `stringL` e outros utilitários de `aux_sys`. A implementação de `stringL` é template no cabeçalho e possui instanciações explícitas em `aux_sys.cpp` para tipos comuns.
- Como `Curves.cpp` é uma unidade mista de templates e funções não-template, a inclusão integral em uma única unidade de teste pode introduzir referências de link além dos métodos efetivamente chamados, dependendo das opções de compilação/linker e da separação de seções. O teste isolado deve incluir/linkar os módulos auxiliares necessários ou primeiro separar o desenho em uma unidade independente.

## Bloqueios já conhecidos, agora consolidados

1. Divergência de assinatura: `Curves.h` declara `Precurve::add_mat(..., size_t&, size_t&, ...)`, enquanto `Curves.cpp` define com `const size_t&`. A declaração e a definição precisam coincidir antes de compilar a implementação.
2. `svg_small_arrowhead`: chamada ativa no corpo de `to_svg`, declaração e implementação comentadas.
3. `ArcN::sort` e `ArcN::LPUdecompose` permanecem TODO; não podem ser tratados como rotinas validadas.
4. `Precurve::size()` contém variável de retorno não inicializada, conforme auditoria anterior; não usar como oráculo de teste.
5. `Precurve::to_svg()` contém FIXME sobre a hipótese de disco com três puncturas; sua saída não constitui validação topológica.
6. `Curves.cpp` não estava incluído nos objetos da build padrão conforme o Makefile previamente inspecionado; a localização do Makefile não foi recuperada nesta etapa. Assim, esses bloqueios dizem respeito à ativação experimental do subsistema, não provam falha da build padrão atual.

## Consequência para o primeiro probe estrutural

O probe mínimo com `Z_mod<3>` e `check()`/junção/`add_mat` continua sendo um bom alvo lógico, mas não está pronto para ser declarado compilável. Antes de executá-lo, preparar uma unidade experimental que:

- corrija apenas a assinatura `add_mat` numa cópia de trabalho;
- evite chamar `to_svg`, `size`, `sort` e `LPUdecompose`;
- resolva o símbolo `svg_small_arrowhead` de forma explícita (ou isole o código SVG);
- inclua/linke as dependências reais de coeficientes e utilitários;
- mantenha a alteração fora do upstream e registre o diff exato.

## Classificação

- **Verificado por inspeção de fonte:** chamadas a `svg_small_arrowhead` estão presentes em `Curves.cpp`; declaração e implementação estão comentadas nos arquivos SVG; divergência de assinatura `add_mat` permanece.
- **Inferência técnica forte:** uma ativação direta do arquivo completo exigirá resolver o símbolo SVG, além das dependências de coeficientes/utilitários.
- **Não verificado:** compilação, linkedição, execução do probe, comportamento de `check()` em runtime e correção matemática/topológica da conversão para precurvas.

## Próximo passo

Montar uma cópia experimental mínima e uma matriz de dependências de link, começando por remover do caminho de teste toda dependência de visualização. Não modificar `cbz20/khtpp` sem autorização explícita.
