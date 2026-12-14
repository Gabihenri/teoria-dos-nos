# Pré-condições para um teste isolado de precurvas no kht++ — 2026-12-14

## Escopo

Continuação da auditoria de `to_precurve()`: identificar se existe infraestrutura de testes ativa e quais dependências do tipo `Precurve` estão disponíveis. Inspeção somente leitura em `cbz20/khtpp`, branch `main`; nenhuma alteração no upstream e nenhum teste compilado/executado nesta etapa.

## Novas constatações verificadas

### 1. A infraestrutura de testes de precurvas está desativada em três camadas

Além da função `Test_Precurves` comentada em `sources/modules/Tests.cpp`, a declaração também está comentada em `sources/headers/Tests.h`:

```cpp
// template<typename Coeff>
// bool Test_Precurves(const int &details=0);
```

Em `sources/main.cpp`, o modo `-t` informa literalmente que os testes ainda precisam ser implementados. Nesse bloco, somente `Test_Cob<Z_mod<2>>(1)` está ativo entre as chamadas visíveis; `Test_Precurves<int>()` aparece comentado.

Consequência: não basta retirar o comentário do corpo de `Test_Precurves`; seria necessário restaurar coerentemente declaração, inclusão/compilação e chamada no modo de teste. Ainda assim, isso só reativaria os exemplos manuais de precurvas, não validaria a conversão `Complex::to_precurve()`.

### 2. A implementação dos tipos geométricos permanece declarada em `Curves.h`

Foi localizado `sources/headers/Curves.h`, que declara:

- `HalfgenID`: localização de um gerador em uma precurva (arco, índice, lado);
- `Halfgen`: gerador de um lado de uma vizinhança de arco, com dados de graduação, próximo gerador e comprimento de junção;
- `ArcN<Coeff>`: vizinhança de arco, com geradores à esquerda/direita, matrizes e permutação;
- `Precurve<Coeff>`: coleção de `ArcN`, com `check()`, `add_join()`, `add_mat()`, `sort()`, `LPUdecompose()` e `to_svg()`.

O comentário da própria classe documenta a convenção `arcNs[0]=b, arcNs[1]=c`. A API é pública no cabeçalho, mas isso não demonstra que os métodos estejam testados ou que a conversão histórica seja correta.

### 3. A restrição de coeficientes exige separar dois testes diferentes

Há dois alvos que não devem ser confundidos:

**Teste estrutural de precurva:** construir diretamente uma `Precurve<Coeff>` com dados controlados e verificar `check()`, `sort()` e consistência. Os exemplos históricos em `Test_Precurves` fazem isso, mas estão desativados.

**Teste da conversão algébrica:** chamar `Complex<BNObj,BNMor,Coeff>::to_precurve()`. A implementação antiga rejeita `Coeff=Z`; portanto, um teste de conversão deve usar um corpo de coeficientes suportado pelo projeto, por exemplo uma especialização `Z_mod<p>` com (p) primo, depois de confirmar as operações algébricas e a instanciação disponíveis na versão. Não escolher `int` para esse teste.

O fato de `Test_Precurves<int>()` aparecer comentado no `main.cpp` não contradiz a restrição: aquele teste constrói precurvas manualmente e não chama necessariamente a conversão de um complexo.

## Plano experimental corrigido

1. Obter uma cópia isolada e reproduzível do upstream, identificando o commit exato usado.
2. Verificar o mecanismo real de build e as unidades de compilação que incluem `Curves.h`, `Complex.h` e `Complex.cpp`.
3. Primeiro compilar um teste estrutural mínimo que apenas constrói uma precurva conhecida e chama `check()`; não tocar ainda em `to_precurve()`.
4. Só depois testar a conversão em um corpo `Z_mod(p)), com (p) primo e suportado pela implementação.
5. Usar um complexo mínimo de quatro pontas com resultado independente conhecido; registrar o complexo de entrada e a saída integral, não apenas o SVG.
6. Conferir se a saída satisfaz `Precurve.check()` e se o resultado geométrico coincide com a construção independente.
7. Só então adaptar o caso de (s_2(0)), preservando as marcações dos punctures e os dados de graduação.
8. Não inferir a precurva de (s_4(0)) a partir de `cxBNr` sem provar a relação com a etapa `cxKhr=cxBNr.cone(1)`.

## O que esta etapa não realizou

- Não clonou nem compilou o repositório.
- Não executou `Test_Precurves`.
- Não reativou `to_precurve()`.
- Não escolheu arbitrariamente um corpo de coeficientes como se a compatibilidade já estivesse provada.
- Não produziu uma precurva para (s_2(0)) ou (s_4(0)).

## Classificação

- **Confirmado:** declaração, função e chamada de `Test_Precurves` estão comentadas/desativadas.
- **Confirmado:** o modo de testes do executável declara que os testes ainda precisam ser implementados e só chama ativamente `Test_Cob<Z_mod<2>>` no trecho examinado.
- **Confirmado:** `Curves.h` preserva as interfaces de `Halfgen`, `ArcN` e `Precurve`.
- **Confirmado:** teste estrutural manual e teste da conversão algébrica têm pré-condições diferentes.
- **Não demonstrado:** que o projeto compile atualmente com a implementação histórica reativada.
- **Não demonstrado:** que qualquer saída dessa implementação coincida com a multicurva de Khovanov de (s_2(0)) ou (s_4(0)).

## Arquivos externos consultados

- [Curves.h](https://github.com/cbz20/khtpp/blob/main/sources/headers/Curves.h)
- [Tests.h](https://github.com/cbz20/khtpp/blob/main/sources/headers/Tests.h)
- [Tests.cpp](https://github.com/cbz20/khtpp/blob/main/sources/modules/Tests.cpp)
- [main.cpp](https://github.com/cbz20/khtpp/blob/main/sources/main.cpp)
- [Complex.cpp](https://github.com/cbz20/khtpp/blob/main/sources/modules/Complex.cpp)
