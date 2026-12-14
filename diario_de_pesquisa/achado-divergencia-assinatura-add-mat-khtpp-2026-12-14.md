# Achado complementar: divergência na assinatura de add_mat — 2026-12-14

## Resumo

A inspeção cruzada de `sources/headers/Curves.h` e `sources/modules/Curves.cpp` revelou uma divergência textual na assinatura de `Precurve<Coeff>::add_mat`.

Declaração no cabeçalho:
```cpp
void add_mat(
    const size_t &arc,
    Side side,
    size_t &start,
    size_t &end,
    const Coeff &coeff
);
```

Definição no arquivo de implementação:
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

Os parâmetros `start` e `end` são `size_t&` na declaração e `const size_t&` na definição. Essas são assinaturas distintas. A definição de uma função-membro template fora da classe deve corresponder à declaração. Portanto, o subsistema precisa de verificação de compilação isolada; não se deve presumir que o método esteja compilável apenas porque a rotina `to_precurve()` está comentada.

## Comportamento de armazenamento confirmado

A implementação de `add_mat()` também confirma uma diferença de ordem:
- lado direito (`side==1)): usa `mat_right.push_back(...)`;
- lado esquerdo (`side==0)): usa `mat_left.insert(mat_left.begin(), ...)`.

Assim, entradas sucessivas são acumuladas em ordem cronológica no lado direito e em ordem inversa de inserção no lado esquerdo. Um teste deve verificar o conteúdo e a posição esperada, sem impor uma falsa simetria de ordenação.

## Consequência para o experimento

1. Antes do teste funcional, compilar uma unidade mínima que inclua `Curves.h` e `Curves.cpp` com as instanciações necessárias.
2. Registrar o diagnóstico exato do compilador, se houver.
3. Não corrigir silenciosamente o upstream. Qualquer correção deve ocorrer apenas numa cópia experimental, com patch mínimo e documentado.
4. Para a bateria de matriz, testar separadamente:
   - uma entrada à esquerda, conferindo que foi inserida no início;
   - uma entrada à direita, conferindo que foi anexada ao fim;
   - os endpoints `from` e `to`, e o coeficiente em (mathbb F_3).

## Correção da especificação anterior

A especificação anterior mencionava que `add_mat()` recebe `size_t&` e propunha variáveis mutáveis. A declaração realmente recebe referências mutáveis, mas a definição no `.cpp` recebe referências constantes. Portanto, a chamada com variáveis mutáveis não resolve a divergência entre declaração e definição. A etapa de compilação deve preceder qualquer conclusão sobre o teste de matriz.

## Limites

Não foi possível compilar nem executar o upstream nesta etapa. O achado é uma inconsistência observada por leitura estática dos dois arquivos, não um diagnóstico emitido por compilador. A hipótese deve ser confirmada numa cópia local quando a conectividade e as dependências estiverem disponíveis.

## Fontes upstream consultadas

- Cabeçalho: https://github.com/cbz20/khtpp/blob/main/sources/headers/Curves.h
- Implementação: https://github.com/cbz20/khtpp/blob/main/sources/modules/Curves.cpp
- Makefile: https://github.com/cbz20/khtpp/blob/main/makefile
