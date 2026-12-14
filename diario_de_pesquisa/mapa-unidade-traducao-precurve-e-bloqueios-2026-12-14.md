# Mapa de tradução e plano de instanciação isolada do subsistema Precurve — 2026-12-14

## Escopo

Continuação da auditoria estática de `cbz20/khtpp`, sem modificar o repositório upstream. O objetivo é estabelecer o menor desenho tecnicamente defensável para uma futura compilação isolada do subsistema `Precurve`, sem alegar que essa compilação foi executada.

Fontes lidas na branch `main`:
- `sources/modules/Curves.cpp`, blob `c388c2fd0f4c7460b17b2d1972999d809fc1aa75`;
- `sources/headers/Curves.h`, blob `eee8acff38b689f508cafd72c7c2ae4df812f6d8`;
- `sources/headers/aux_svg.h`, blob `83bd4bf557a267ea7e4bf8d4c26fdbd067927051`;
- `sources/headers/aux_sys.h`, blob `6300b8b2d15e24223e574609ded5ccbe124af308`;
- `sources/headers/constants.h`;
- `sources/headers/Coefficients.h`.

## 1. Descoberta: Curves.cpp é uma unidade de implementação mista

O início de `Curves.cpp` contém:

```cpp
#ifndef CURVES_TPP
#define CURVES_TPP
#ifndef CURVES_H
#include "../headers/Curves.h"
#include "../headers/constants.h"
#endif
```

O arquivo contém simultaneamente:
- definições de templates (`DoubleArrow<Coeff>`, `ArcN<Coeff>`, `Precurve<Coeff>`);
- definições não-template (`weight_to_string`, construtor e métodos de `HalfgenID`, métodos de `Halfgen`, `diverge`).

Consequência: não é seguro incluir `Curves.cpp` em várias unidades de tradução. Uma unidade de tradução experimental única é uma estratégia plausível para manter as definições de template visíveis e emitir as funções não-template uma única vez.

## 2. Dependências declaradas

`Curves.h` inclui:
- STL: iostream, fstream, map, vector;
- `Eigen/SparseCore`;
- `aux_sys.h`;
- `aux_svg.h`;
- `Coefficients.h`;
- `BNAlgebra.h`.

`Curves.cpp` inclui explicitamente também `constants.h` (condicionado pelo macro `CURVES_H`). As declarações auxiliares usadas no corpo — por exemplo `size_t2int`, `stringL`, `Lengths`, `svg_line`, `svg_bezier`, `svg_small_arrowhead`, `svg_text` e `svg_circle` — são fornecidas pelos headers auxiliares incluídos por `Curves.h`.

A unidade isolada não é, portanto, autossuficiente em headers padrão: depende da árvore de headers do projeto e de Eigen.

## 3. Estratégia mínima de unidade de tradução

Esboço de arquivo experimental (não criado no upstream):

```cpp
// Curves_precurve_probe.cpp
#include "../headers/Curves.h"
#include "Curves.cpp"

// A instanciação explícita deve ser reduzida ao conjunto realmente
// requerido pelo teste, depois de conferir os símbolos e operadores.
template class DoubleArrow<Z_mod<3>>;
template class ArcN<Z_mod<3>>;
template class Precurve<Z_mod<3>>;
```

A inclusão prévia de `Curves.h` faz com que o `#ifndef CURVES_H` interno de `Curves.cpp` não reinsira os headers; o corpo de implementação continua sendo incluído. O nome/extensão e o caminho são apenas uma proposta. Não adicionar `Curves.cpp` como objeto separado ao Makefile enquanto esse arranjo de inclusão for usado.

### Cuidado com instanciação explícita ampla

`template class Precurve<Z_mod<3>>` e `template class ArcN<Z_mod<3>>` são um ponto de partida de investigação, não uma solução compilada. Instanciar todos os métodos pode revelar requisitos de operadores ou símbolos não necessários ao teste de conversão. A alternativa mais controlada é instanciar seletivamente os métodos efetivamente usados pelo protótipo e manter as definições visíveis na mesma unidade de tradução. A escolha depende do primeiro diagnóstico real do compilador.

## 4. Dependências de link

A unidade de tradução poderá compilar e ainda assim exigir objetos do projeto no link:
- `aux_svg.cpp` para rotinas SVG;
- `aux_sys.cpp` para utilitários de strings, tamanhos e sistema de arquivos;
- `Coefficients.cpp` para implementações de coeficientes;
- demais objetos que forneçam símbolos chamados por `BNAlgebra.h` ou pelos headers transitivos, conforme os símbolos efetivamente instanciados.

A lista é uma previsão a partir dos headers e chamadas observadas; o conjunto definitivo deve vir do primeiro link real. A existência desses arquivos no Makefile não foi aqui usada como prova de compilabilidade.

## 5. Dois bloqueios de qualidade encontrados no código-fonte

### 5.1 Divergência em add_mat

Declaração em `Curves.h`:

```cpp
void add_mat(const size_t &arc, Side side,
             size_t &start, size_t &end, const Coeff &coeff);
```

Definição em `Curves.cpp`:

```cpp
void Precurve<Coeff>::add_mat(const size_t &arc, Side side,
                              const size_t &start, const size_t &end,
                              const Coeff &coeff)
```

A definição não altera `start` nem `end`. A forma `const size_t&` é semanticamente mais coerente e compatível com os call sites observados (lvalues), mas a divergência deve ser tratada como defeito potencial de integração do subsistema, não como falha comprovada da build normal: o arquivo não integra a build padrão observada e `to_precurve()` está desativada.

### 5.2 Comportamento indefinido em Precurve::size

O código atual contém:

```cpp
int Precurve<Coeff>::size() const
{
     int output;
     for (auto arcN : arcNs) {
          output += arcN.size();
     };
     return output;
}
```

`output` não é inicializada antes da soma. Portanto, qualquer uso de `Precurve::size()` lê um valor indeterminado e tem comportamento indefinido. A correção local óbvia seria inicializar com zero e evitar cópia de cada `ArcN`:

```cpp
int output = 0;
for (const auto &arcN : arcNs) {
     output += arcN.size();
}
```

Essa é uma proposta de patch, não uma alteração realizada. Antes de aplicar, convém verificar se o tipo de retorno `int` é suficiente para os tamanhos admissíveis.

## 6. Métodos que não podem sustentar validação geométrica nesta fase

- `ArcN::sort()` e `ArcN::LPUdecompose()` continuam TODO.
- `Precurve::to_svg()` contém FIXME explícito sobre a hipótese de disco com três puncturas.
- `Precurve::check()` não valida a geometria da curva nem a equivalência de tipo D.
- `Precurve::size()` tem o defeito de inicialização descrito acima.
- `half_weight()` tem FIXME registrado anteriormente.

Assim, um primeiro teste estrutural deve evitar chamar `sort()`, `LPUdecompose()` ou usar `to_svg()` como certificado geométrico. A função `check()` pode ser usada apenas como verificação estrutural limitada, com seu escopo explicitado.

## 7. Plano de teste em fases

1. Criar uma unidade de tradução isolada no ambiente de pesquisa, sem editar o upstream.
2. Compilar apenas essa unidade com os includes e flags reais do projeto.
3. Resolver erros de compilação um a um, distinguindo template, cabeçalho, operador e assinatura.
4. Fazer link contra os objetos auxiliares necessários.
5. Construir uma fixture mínima com `Z_mod<3>`, sem depender de `sort()`, `LPUdecompose()` ou `to_svg()`.
6. Testar invariantes locais: cardinalidades, índices válidos, reciprocidade de junções, consistência das matrizes e ausência de coeficientes nulos em setas que deveriam representar diferenciais.
7. Só então estudar a integração com `Complex::to_precurve()`, que permanece desativada.
8. Separar explicitamente o teste estrutural do teste geométrico e de qualquer afirmação de equivalência tipo D ou bigraduação.

## 8. Estado e limitações

- Esta etapa foi análise estática baseada nos arquivos públicos lidos pela integração GitHub.
- Não houve clone local, compilação, link, execução de fixture ou teste automatizado.
- O repositório `cbz20/khtpp` não foi alterado.
- Nenhuma conclusão sobre o motivo histórico da desativação de `to_precurve()` foi inferida.
- A próxima evidência decisiva é um diagnóstico de compilador obtido em ambiente local com a árvore completa e as dependências reais.

## Conclusão

O menor caminho tecnicamente justificável é uma unidade de tradução experimental única que inclua `Curves.h` e, em seguida, as definições de `Curves.cpp`, seguida de instanciação controlada para `Z_mod<3>`. Antes de qualquer teste de conversão, é necessário tratar a divergência de assinatura de `add_mat` e o comportamento indefinido de `Precurve::size()` em um patch isolado. A compilação ainda não foi demonstrada.
