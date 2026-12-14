# Especificação do primeiro teste estrutural independente de Precurve — 2026-12-14

## 1. Propósito e escopo

Esta etapa transforma a auditoria do subsistema `Precurve` do kht++ em um teste estrutural mínimo, reproduzível e falsificável. O teste não pretende validar a conversão `to_precurve()), nem provar equivalência tipo D ou correção geométrica. Seu propósito é verificar, em uma cópia experimental, a representação de geradores, identificadores, junções recíprocas, permutações e entradas de matriz.

Repositório upstream inspecionado: `cbz20/khtpp`, branch `main`, somente leitura. Repositório de pesquisa: `Gabihenri/teoria-dos-nos`.

## 2. Dados mínimos propostos

Usar o corpo finito (mathbb F_3=mathbb Z/3mathbb Z), com coeficientes (0,1,2). O cabeçalho `Coefficients.h` documenta `Z_mod<P>` como corpo para (P) primo e define construtor `Z_mod(int)`; o código possui instanciações para (P=3).

Construir dois arcos, (B) e (C), cada um com um gerador à esquerda e um à direita:
- (B.left[0]) recebe ID ((0,0,0));
- (B.right[0]) recebe ID ((0,0,1));
- (C.left[0]) recebe ID ((1,0,0));
- (C.right[0]) recebe ID ((1,0,1)).

Cada `ArcN` terá matrizes vazias e permutação (X=[0]). Como cada lado tem um único gerador, (X=[0]) é a única bijeção possível entre os índices. A ordem dos arcos segue o comentário do código: `arcNs[0]=b), `arcNs[1]=c).

Pseudocódigo conceitual (não compilado):
```cpp
using F = Z_mod<3>;
Halfgens BL{{Halfgen({0,0,0}, 0, 0)}};
Halfgens BR{{Halfgen({0,0,1}, 0, 0)}};
Halfgens CL{{Halfgen({1,0,0}, 0, 0)}};
Halfgens CR{{Halfgen({1,0,1}, 0, 0)}};

ArcN<F> B{BL, BR, {}, {}, {0}};
ArcN<F> C{CL, CR, {}, {}, {0}};
Precurve<F> P{{B,C}};
```

Nota: o pseudocódigo registra a intenção dos argumentos; a compatibilidade exata das listas de inicialização deve ser confirmada na compilação local.

## 3. Teste A — IDs e representação inicial

Critérios:
1. Os quatro IDs devem ser distintos.
2. Os IDs esquerdos devem ter `side=0`; os direitos, `side=1`.
3. Cada ID deve apontar para o arco e índice corretos.
4. `to_string()` deve listar os geradores nos lados correspondentes e as permutações `[0]).

Não usar `Precurve::size()` como critério: a implementação atual declara `int output;` sem inicialização antes de acumular os tamanhos, produzindo comportamento indefinido.

## 4. Teste B — junção recíproca no lado esquerdo

Aplicar:
```cpp
P.add_join(HalfgenID{0,0,0}, HalfgenID{1,0,0}, 1);
```

Invariantes esperados, conferidos diretamente:
- (B.left[0].next=C.left[0].halfgenID);
- (C.left[0].next=B.left[0].halfgenID);
- (B.left[0].joinlength=+1);
- (C.left[0].joinlength=-1).

O código de `Precurve::add_join()` implementa precisamente a atribuição `from -> to` com comprimento (k) e a atribuição recíproca `to -> from` com comprimento (-k). O método `check()` deve retornar verdadeiro para este caso, mas isso será apenas uma verificação adicional, não a única asserção.

Como os campos de `Halfgen` são privados, o teste independente precisará de uma das alternativas na cópia experimental:
- adicionar acessores somente de leitura para `halfgenID`, `next` e `joinlength`; ou
- testar a representação textual completa com comparação exata, após confirmar o formato emitido por `Halfgen::to_string()`.

A primeira alternativa é preferível por evitar que mudanças cosméticas na saída textual quebrem o teste.

## 5. Teste C — junção recíproca no lado direito

Aplicar separadamente:
```cpp
P.add_join(HalfgenID{0,0,1}, HalfgenID{1,0,1}, 2);
```

Invariantes:
- (B.right[0].next=C.right[0].halfgenID);
- (C.right[0].next=B.right[0].halfgenID);
- comprimentos (+2) e (-2).

Este caso é essencial porque a auditoria mostrou que `Precurve::check()` percorre apenas os geradores esquerdos. Portanto, `check()==true` não testa este segundo par. O teste deve inspecionar explicitamente os campos direitos por acessores de teste.

## 6. Teste D — entradas de matriz

Usar índices mutáveis porque a assinatura atual de `Precurve::add_mat()` recebe `size_t&`:
```cpp
size_t from = 0;
size_t to = 0;
P.add_mat(0, Side{0}, from, to, F{1});
```

O caso diagonal (from=to=0) deve produzir uma entrada constante com coeficiente (1) em `B.mat_left`. Um segundo caso, com índices diferentes, exigiria pelo menos dois geradores e deve ser deixado para a segunda bateria.

Invariantes:
- a entrada está no arco e lado indicados;
- `get_from()==0), `get_to()==0);
- o coeficiente armazenado é (1inmathbb F_3);
- `is_constant()` é verdadeiro.

Os métodos de leitura de `DoubleArrow` para índices são públicos. O campo `coeff` é privado; conferir o coeficiente por `to_string()` ou acrescentar acessor somente de leitura na cópia experimental.

## 7. Teste E — validação negativa deliberada

Criar, em uma instância separada, uma junção assimétrica alterando diretamente um dos lados por acessor de teste: por exemplo, (B.left[0]) aponta para (C.left[0]), mas (C.left[0]) não aponta de volta. A asserção externa deve detectar a assimetria. `check()` também deve rejeitar essa instância se a inconsistência ocorrer no lado esquerdo que ele percorre.

Criar outra instância com assimetria somente no lado direito. O teste externo deve rejeitá-la mesmo que `check()` possa retornar verdadeiro. Este é um teste de regressão que demonstra a limitação conhecida do verificador atual.

## 8. O que não executar nesta bateria

Não chamar:
- `Precurve::size()`, pelo acumulador não inicializado;
- `ArcN::sort()` ou `ArcN::LPUdecompose()`, ambos TODO;
- `Precurve::sort()`, pois depende de rotinas de ordenação ainda incompletas;
- `half_weight()`/ `weight()` como oráculos, devido aos FIXME já identificados;
- `to_svg()` como certificado de geometria;
- `to_precurve()`, que ainda não está compilada nem integrada.

## 9. Critério de aprovação

A bateria estrutural só será considerada aprovada quando, em ambiente local:
1. compilar com C++17 e Eigen;
2. construir os dois arcos e a precurva;
3. passar as asserções independentes dos IDs;
4. passar as junções recíprocas dos lados esquerdo e direito;
5. passar a leitura da entrada de matriz;
6. detectar as duas configurações assimétricas deliberadas;
7. registrar saída integral e código exato usado.

Até lá, esta é uma especificação de teste, não um teste executado.

## 10. Limites matemáticos

Mesmo aprovada, a bateria não demonstra:
- que a precurva representa uma multicurva geometricamente correta;
- que a conversão do complexo Bar–Natan é correta;
- que (s_2(0)) ou (s_4(0)) é preservada por (D_0);
- equivalência de estruturas tipo D;
- equivalência bigradada ou valor de deslocamento absoluto.

Ela apenas elimina uma classe de erros de representação antes de se testar a conversão.

## Fontes upstream

- `Curves.h`: https://github.com/cbz20/khtpp/blob/main/sources/headers/Curves.h
- `Curves.cpp`: https://github.com/cbz20/khtpp/blob/main/sources/modules/Curves.cpp
- `Coefficients.h`: https://github.com/cbz20/khtpp/blob/main/sources/headers/Coefficients.h
- `Tests.cpp`: https://github.com/cbz20/khtpp/blob/main/sources/modules/Tests.cpp
- `makefile`: https://github.com/cbz20/khtpp/blob/main/makefile
