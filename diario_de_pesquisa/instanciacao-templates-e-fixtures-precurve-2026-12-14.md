# Arquitetura de instanciação e fixtures legadas de Precurve — 2026-12-14

## Objetivo

Aprofundar a viabilidade de compilar isoladamente o subsistema de precurvas, verificando como as definições template são disponibilizadas e se já existe uma fixture histórica utilizável.

## 1. Descoberta: Curves.cpp contém definições template, mas não foi localizada instanciação explícita

A inspeção de `sources/modules/Curves.cpp` mostra que os métodos de `ArcN<Coeff>` e `Precurve<Coeff>` são definidos como templates. A busca no repositório por `template class Precurve` e `template class ArcN` não localizou instanciações explícitas dessas classes.

O arquivo termina após as definições dos métodos e o `#endif`; não foi encontrada seção de instanciação explícita para `Precurve<Z_mod<3>>) ou `ArcN<Z_mod<3>>).

Consequência técnica: simplesmente adicionar `Curves.o` à lista `OBJECTS` não basta, por si só, para disponibilizar todas as especializações template requeridas por outra unidade de tradução. É necessário escolher uma estratégia:
- incluir as definições de `Curves.cpp` na unidade de tradução que usa as especializações; ou
- adicionar instanciações explícitas para os tipos de coeficientes necessários, com declarações correspondentes e dependências resolvidas.

A primeira estratégia é mais simples para o protótipo isolado. A segunda é mais adequada para uma integração organizada, mas exige inventário dos tipos de coeficientes e dos métodos que devem ser instanciados.

## 2. Fixture histórica já existe, embora desativada

Em `sources/modules/Tests.cpp`, entre aproximadamente as linhas 754 e 839, há uma função `Test_Precurves` inteiramente comentada. Ela constrói duas precurvas manuais e fornece dados concretos para `Halfgen`, `ArcN), matrizes e permutações.

A fixture denominada “curve 2” usa:
- arco B com 3 geradores em cada lado;
- arco C com 4 geradores em cada lado;
- permutação de B: `{0,1,2}`;
- permutação de C: `{0,1,2,3}`;
- entradas de matriz nos quatro lados;
- junções com comprimentos positivos, negativos e zero.

Ela é útil como fonte de um caso de regressão histórico, mas não deve ser tratada como teste aprovado: a função está comentada, chama `sort()` (que depende de código marcado TODO em `ArcN`) e chama `to_svg()` sem que a hipótese geométrica do método esteja validada.

## 3. Correção do plano de testes

A bateria deve agora ser dividida:

### Fase I — compilação e representação mínima
- Usar fixture mínima própria, sem chamar `sort()`, `LPUdecompose()`, `weight()` ou `to_svg()`.
- Definir estratégia explícita de instanciação template antes de compilar.
- Capturar primeiro o diagnóstico da divergência de `add_mat()`, sem patch inicial.
- Resolver a divergência apenas na cópia experimental.
- Conferir se métodos não-template definidos em `Curves.cpp` geram símbolos duplicados caso o arquivo seja incluído em mais de uma unidade.

### Fase II — fixture histórica
- Reproduzir a “curve 2” como teste de regressão, após a Fase I.
- Comparar a saída textual e os invariantes externos.
- Não chamar `sort()` até implementar e testar as rotinas TODO de `ArcN`.
- Não considerar `check()` suficiente: ele percorre somente `left`.

## 4. Questão sobre a fixture mínima anterior

A proposta anterior usava um gerador em cada lado de cada arco e permutação `{0}`. Isso é estruturalmente plausível, mas a semântica geométrica e as convenções de junção não estão documentadas o suficiente para chamá-la de precurva geometricamente válida. Nesta etapa, ela deve ser classificada apenas como fixture de armazenamento para testes unitários.

A fixture histórica “curve 2” também não prova, por si, validade matemática: é um exemplo legado escrito no código, mas o teste está desativado e depende de rotinas incompletas.

## 5. Estado de compilação

Não houve clone, compilação, execução ou alteração do repositório upstream. A tentativa anterior de clone falhou por resolução DNS do ambiente. O estado desta nota é análise estática baseada nos arquivos publicados.

## Fontes upstream

- `Curves.cpp`: https://github.com/cbz20/khtpp/blob/main/sources/modules/Curves.cpp
- `Curves.h`: https://github.com/cbz20/khtpp/blob/main/sources/headers/Curves.h
- `Tests.cpp`: https://github.com/cbz20/khtpp/blob/main/sources/modules/Tests.cpp
- `Tests.h`: https://github.com/cbz20/khtpp/blob/main/sources/headers/Tests.h
- `makefile`: https://github.com/cbz20/khtpp/blob/main/makefile

## Conclusão

O bloqueio de integração tem duas camadas independentes: a divergência da assinatura de `add_mat()) e a estratégia ausente/indefinida de instanciação das classes template. A próxima tentativa de compilação deve resolver ambas explicitamente, sem confundir a compilação de uma unidade com a disponibilidade de suas especializações template.
