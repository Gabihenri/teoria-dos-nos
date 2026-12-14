# Primeiro probe estrutural mínimo de Precurve<Z_mod<3>> — 2026-12-14

## Objetivo

Definir um probe de compilação e execução deliberadamente pequeno para o subsistema Precurve, sem afirmar que foi compilado. O probe deve exercitar somente construção de arco, junção recíproca, inserção de uma seta matricial e a checagem estrutural disponível.

Fontes upstream consultadas, somente leitura:
- `Curves.h`, blob `eee8acff38b689f508cafd72c7c2ae4df812f6d8`;
- `Curves.cpp`, blob `c388c2fd0f4c7460b17b2d1972999d809fc1aa75`;
- `Coefficients.cpp` e `specialization/Coefficients.h`.

## 1. Bloqueador de compilação identificado

A divergência de assinatura de `Precurve::add_mat` não é apenas uma preferência de API. O cabeçalho declara:

```cpp
void add_mat(const size_t &arc, Side side,
             size_t &start, size_t &end, const Coeff &coeff);
```

A definição correspondente em `Curves.cpp` usa `const size_t&` para `start` e `end`. Uma definição fora da classe de membro-template precisa corresponder a uma declaração existente. Logo, a inclusão de `Curves.cpp` deve ser bloqueada pelo compilador enquanto a divergência persistir, independentemente de o método ser chamado.

Correção mínima proposta no cabeçalho experimental:

```cpp
void add_mat(const size_t &arc, Side side,
             const size_t &start, const size_t &end,
             const Coeff &coeff);
```

Essa alteração deve existir somente na cópia de trabalho de teste até ser validada. O upstream continua sem alterações.

## 2. Probe proposto

O seguinte é um esqueleto de teste, não um arquivo executado. Ele pressupõe que a cópia de trabalho contenha a correção de assinatura acima e que os caminhos de include sejam ajustados à localização real do arquivo:

```cpp
#include "../headers/Curves.h"
#include "../modules/Curves.cpp"

int main()
{
    using C = Z_mod<3>;

    Halfgens left;
    left.emplace_back(HalfgenID{0, 0, false}, 0, 0);
    left.emplace_back(HalfgenID{0, 1, false}, 1, 2);

    Halfgens right;
    DoubleArrows<C> mat_left;
    DoubleArrows<C> mat_right;
    Permutation X;

    ArcN<C> arc(left, right, mat_left, mat_right, X);
    ArcNs<C> arcs;
    arcs.push_back(arc);

    Precurve<C> curve(arcs);

    curve.add_join(
        HalfgenID{0, 0, false},
        HalfgenID{0, 1, false},
        1
    );

    if (!curve.check()) return 1;

    const size_t start = 0;
    const size_t end = 1;
    curve.add_mat(0, false, start, end, C(1));

    const auto &matrix = curve.arcNs[0].mat_left;
    if (matrix.size() != 1) return 2;
    if (matrix[0].get_from() != 0) return 3;
    if (matrix[0].get_to() != 1) return 4;

    return 0;
}
```

### Por que esse probe é mais seguro que a instanciação explícita da classe inteira

Não usar inicialmente:

```cpp
template class Precurve<Z_mod<3>>;
```

A instanciação explícita da classe pode forçar a compilação de métodos que o primeiro teste não utiliza, inclusive caminhos com TODO/FIXME ou requisitos adicionais. O probe chama os métodos necessários e deixa o compilador instanciar implicitamente apenas esses usos.

A inclusão de `Curves.cpp` deve ocorrer em uma única unidade de tradução, pois o arquivo também define funções não-template, como métodos de `HalfgenID` e `Halfgen`. Não compilar simultaneamente `Curves.cpp` como objeto separado.

## 3. O que o probe verifica — e o que não verifica

Se compilado e executado com sucesso, o probe verificará apenas:
- construção de `ArcN<Z_mod<3>>` e `Precurve<Z_mod<3>>`;
- junção recíproca entre dois halfgens do lado esquerdo;
- aceitação dessa estrutura pelo `Precurve::check()`;
- inserção de uma seta em `mat_left`;
- índices `from` e `to` preservados na seta.

Ele não verifica:
- a geometria de uma precurve em disco com três puncturas;
- equivalência de tipo D;
- correção de `to_precurve()`;
- homotopia ou isotopia;
- bigraduação de Khovanov;
- ordenação de setas, decomposição LPU ou correção de `to_svg()`.

A checagem `Precurve::check()` percorre apenas os halfgens do lado esquerdo e testa IDs e reciprocidade de junções. Não é um certificado geométrico global.

## 4. Coeficientes e link

O projeto inclui especializações explícitas de `Z_mod<VALUE>` para os valores 2, 3, 5, 7 e `custom_coeff` por meio de `sources/specialization/Coefficients.h`, incluído em `Coefficients.cpp`. Assim, `Z_mod<3>` tem suporte explícito no subsistema de coeficientes do projeto.

Ainda assim, o executável pode exigir link com os objetos que definem símbolos chamados pela unidade, em especial utilitários de `aux_sys` e rotinas SVG/coeficientes, dependendo dos símbolos efetivamente retidos. A lista final deve ser determinada pelo linker, não presumida neste documento.

## 5. Correção de segurança separada: Precurve::size()

O defeito de variável não inicializada em `Precurve::size()` permanece. O probe acima evita chamar `size()`, portanto não mascara nem depende dessa correção. Antes de integrar conversão real, aplicar e testar separadamente:

```cpp
int output = 0;
for (const auto &arcN : arcNs) {
    output += arcN.size();
}
return output;
```

## 6. Critérios de aceite do primeiro teste real

- [ ] A cópia de trabalho upstream está identificada por commit e sem modificações no repositório original.
- [ ] A assinatura de `add_mat` foi corrigida somente na cópia experimental.
- [ ] A unidade de tradução compila sem erros.
- [ ] O link termina sem símbolos indefinidos.
- [ ] O executável retorna 0.
- [ ] Testes negativos demonstram que junção não recíproca é rejeitada por `check()` (sem extrapolar para o lado direito).
- [ ] O log registra compilador, versão, flags, dependências, comandos e saída integral.

## 7. Estado desta etapa

Este registro é uma especificação executável proposta, mas ainda não executada. Não houve compilação, link ou execução. A leitura dos arquivos foi feita pela integração GitHub; a tentativa anterior de clone local falhou por indisponibilidade de DNS. Nenhuma alteração foi feita em `cbz20/khtpp`.

## Conclusão

A descoberta mais importante é que a divergência de assinatura de `add_mat` é um bloqueador direto para compilar a implementação `Curves.cpp` com seu cabeçalho atual. O primeiro teste deve corrigir essa divergência apenas na cópia isolada e instanciar implicitamente os métodos usados pelo probe, evitando uma instanciação explícita indiscriminada da classe. Esse teste é um ensaio de integridade estrutural de baixo nível, não uma prova sobre a ação de torções de Dehn nem sobre as multicurvas de Khovanov.
