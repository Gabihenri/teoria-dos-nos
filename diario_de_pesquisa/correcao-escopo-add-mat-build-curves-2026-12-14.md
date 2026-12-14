# Correção de escopo: assinatura add_mat e ausência de Curves.cpp no build padrão — 2026-12-14

## Objetivo

Refinar o achado anterior sobre `Precurve::add_mat()` e distinguir claramente:
- inconsistência estática entre declaração e definição;
- participação efetiva do subsistema no build padrão;
- diagnóstico de compilador, que ainda não foi obtido.

## 1. Declaração e definição

Em `sources/headers/Curves.h`, a declaração de `Precurve<Coeff>::add_mat` usa:
```cpp
void add_mat(
    const size_t &arc,
    Side side,
    size_t &start,
    size_t &end,
    const Coeff &coeff
);
```

Em `sources/modules/Curves.cpp`, a definição fora da classe usa:
```cpp
template<typename Coeff>
void Precurve<Coeff>::add_mat(
    const size_t &arc,
    Side side,
    const size_t &start,
    const size_t &end,
    const Coeff &coeff
)
```

As referências `size_t&` e `const size_t&` são tipos distintos. A definição de membro deve corresponder à declaração. Se essa unidade for compilada como implementação da classe declarada no cabeçalho, essa diferença deverá ser corrigida antes de se esperar uma definição correspondente.

## 2. Ausência no build padrão

O `makefile` define:
```make
OBJECTS = aux_svg.o aux_sys.o Coefficients.o BNAlgebra.o Cob.o Chain.o Complex.o Tangles.o Tests.o
```

Não há `Curves.o` nessa lista. A inspeção anterior também constatou que a declaração/implementação da conversão `to_precurve()` e a bateria `Test_Precurves` estão comentadas em outros pontos do repositório.

Conclusão limitada: o subsistema de curvas não integra o conjunto de objetos do build padrão indicado por esse makefile. Isso explica por que não devemos afirmar que a divergência de `add_mat()` já provoca falha no build padrão.

## 3. O que está e o que não está demonstrado

Demonstrado por inspeção estática:
- declaração e definição de `add_mat()` têm tipos de referência diferentes;
- `Curves.cpp` não consta na variável `OBJECTS` do makefile;
- a conversão e o teste de precurvas permanecem desativados nos pontos já auditados.

Não demonstrado:
- mensagem concreta de erro emitida por clang++ ou g++;
- compilação isolada do arquivo;
- causa histórica para a exclusão do subsistema;
- se há outro mecanismo externo de compilação não documentado pelo makefile.

Não foi feita compilação nesta etapa.

## 4. Plano experimental revisado

A integração experimental deverá ocorrer numa cópia separada, sem alterar `cbz20/khtpp`:
1. Obter uma cópia local completa do upstream e a dependência Eigen.
2. Criar um alvo de compilação isolado para `Curves.cpp`, com as mesmas flags C++17.
3. Capturar o primeiro diagnóstico do compilador antes de fazer qualquer correção.
4. Se o diagnóstico confirmar a incompatibilidade de `add_mat()`, aplicar patch mínimo apenas na cópia experimental, escolhendo a assinatura de acordo com a intenção de API.
5. Verificar também instanciações explícitas/templates e símbolos não-template definidos em `Curves.cpp), para evitar erros de ligação posteriores.
6. Somente após compilação limpa, implementar os testes estruturais de junção e matriz.

A escolha entre referências mutáveis e constantes deve ser deliberada: a API declarada permite receber variáveis mutáveis, mas a implementação não modifica `start` nem `end`. Uma assinatura de referências constantes parece coerente com o corpo atual, mas não deve ser aplicada ao upstream sem teste e sem avaliar os chamadores.

## 5. Fontes consultadas

- Cabeçalho: https://github.com/cbz20/khtpp/blob/main/sources/headers/Curves.h
- Implementação: https://github.com/cbz20/khtpp/blob/main/sources/modules/Curves.cpp
- Makefile: https://github.com/cbz20/khtpp/blob/main/makefile
- Complex.cpp: https://github.com/cbz20/khtpp/blob/main/sources/modules/Complex.cpp
- Tests.h: https://github.com/cbz20/khtpp/blob/main/sources/headers/Tests.h

## Conclusão

A divergência de assinatura é um bloqueio previsível para a integração direta da unidade, mas ainda não é um erro de compilação observado. O build padrão não compila `Curves.cpp`. O próximo resultado válido exige uma compilação isolada real, após recuperar as fontes e dependências localmente.
