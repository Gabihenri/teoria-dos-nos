# Ambiente de compilação e limites do primeiro teste de precurvas — 2026-12-14

## Escopo

Continuação da auditoria somente de leitura do repositório upstream `cbz20/khtpp`, visando preparar um teste isolado da conversão `Complex<BNObj,BNMor,Coeff>::to_precurve()`. Nenhum arquivo do upstream foi alterado. Este registro pertence ao projeto de pesquisa `Gabihenri/teoria-dos-nos`.

## 1. Sistema de compilação localizado

A documentação oficial em `docs/Installation.md` descreve a compilação em Linux com:
- compilador C++17 (`clang++` ou `g++`);
- biblioteca padrão C++;
- Eigen, biblioteca de templates instalada separadamente;
- execução de `make` na raiz do repositório.

O arquivo `makefile` confirma:
- `CXX = clang++` por padrão (há alternativa comentada para `g++`);
- `-std=c++17`, otimização `-O3`, avisos `-Wall`;
- dependência Eigen apontada por `PATH_EIGEN = ../libraries/Eigen`;
- objetos principais: `aux_svg.o`, `aux_sys.o`, `Coefficients.o`, `BNAlgebra.o`, `Cob.o`, `Chain.o`, `Complex.o`, `Tangles.o`, `Tests.o`;
- binário principal produzido: `kht++`.

Fontes consultadas:
- `docs/Installation.md`, blob `03d21b19c15a4ee3fa081bdbd65926833665c495`.
- `makefile`, blob `b9ab9a02fef11b0b6fb24573cde5604c3488d5e0`.

Links:
- https://github.com/cbz20/khtpp/blob/main/docs/Installation.md
- https://github.com/cbz20/khtpp/blob/main/makefile

## 2. Coeficientes para a conversão

A implementação comentada de `to_precurve()` contém uma verificação explícita: se `which_coeff(Coeff(0)) == "Z"`, emite erro e retorna a precurva inicial, sem efetuar a conversão. O comentário da rotina afirma que as demais especializações são tratadas como corpos.

A busca no código confirmou instanciações de `Complex` e `BNAlgebra` para `Z_mod<2>`, `Z_mod<3>`, `Z_mod<5>` e `Z_mod<7>`. Assim, `Z_mod<3>` é uma opção concreta para o primeiro ensaio: é um corpo finito e possui especialização explícita no código consultado.

Fontes:
- `sources/modules/Complex.cpp`: especializações para `Z_mod<2,3,5,7>`; implementação de `to_precurve()` integralmente dentro de comentário de bloco.
- `sources/modules/BNAlgebra.cpp`: especializações correspondentes de `BNAlgebra`.
- `sources/modules/Coefficients.cpp` e `sources/headers/Coefficients.h`: declaração/implementação de `which_coeff`.

Isto estabelece compatibilidade aparente no nível das instanciações visíveis; ainda não comprova que a conversão compila ou executa corretamente com `Z_mod<3>`.

## 3. Limite importante de `Precurve::check()`

A implementação de `Precurve<Coeff>::check()` percorre os geradores do lado esquerdo de cada `ArcN`. Para esses geradores, verifica:
1. índice do arco;
2. índice local;
3. lado igual a esquerdo;
4. quando há junção, retorno recíproco pelo campo `next`.

Na implementação consultada, esse método não percorre de forma equivalente os geradores do lado direito, nem certifica por si só a correção geométrica da precurva, a validade das matrizes de cruzamentos ou a equivalência com o complexo original. Portanto, `check()==true` é apenas uma verificação estrutural parcial; não será aceito como prova da conversão correta.

A própria implementação de `ArcN::LPUdecompose()` e `ArcN::sort()` contém comentários `TODO`. Isso deve ser levado em conta ao planejar qualquer teste que dependa dessas rotinas.

Fonte:
- `sources/modules/Curves.cpp`, blob `ec358eb37d3c7a68aa0abe547d74197d855cd28d`.
- https://github.com/cbz20/khtpp/blob/main/sources/modules/Curves.cpp

## 4. Consequência para o plano experimental

O próximo teste deve ser dividido em camadas, sem confundir seus alcances:

**Camada A — estrutura isolada.** Construir manualmente uma `Precurve<Z_mod<3>>` mínima, com dados controlados, e testar construção, `check()`, serialização e ordenação apenas se as pré-condições forem satisfeitas. Esse ensaio testa estruturas de dados, não `to_precurve()`.

**Camada B — conversão mínima.** Em ambiente local isolado, reativar apenas em cópia experimental a declaração e a implementação necessárias, compilar com Eigen disponível e `Z_mod<3>`, e usar um complexo mínimo cujo resultado geométrico seja conhecido independentemente. A rotina não deve ser reativada no upstream.

**Camada C — casos de pesquisa.** Somente depois de validar a camada B, testar casos correspondentes a (s_2(0)) e, depois, (s_4(0)), comparando os dados obtidos com a descrição independente das multicurvas e das estruturas tipo D.

## 5. Estado e limitações

- Sistema de compilação: localizado e documentado.
- Dependência externa: Eigen; caminho precisa ser ajustado ao ambiente de teste.
- Corpo finito candidato: `Z_mod<3>`, com especializações encontradas.
- `to_precurve()`: permanece comentada no upstream; não foi compilada nem executada.
- `Test_Precurves`: continua desativada nas camadas já identificadas.
- Nenhuma clonagem, compilação, execução ou alteração no repositório upstream foi realizada nesta etapa.
- Não foi determinada a razão histórica pela qual a conversão e os testes foram desativados.
- Nenhuma conclusão geométrica sobre (s_{2n}(0)), nem equivalência tipo D ou bigradada, decorre desta auditoria de infraestrutura.

## Conclusão

A principal incerteza operacional foi reduzida: já sabemos como o projeto deve ser compilado e qual corpo finito explicitamente suportado pode ser usado como candidato inicial. O risco matemático e computacional permanece na conversão propriamente dita e na insuficiência de `Precurve::check()` como certificado. O próximo passo correto é preparar e executar um teste isolado, sem tocar no repositório original.


## 6. Tentativa de preparar cópia local nesta sessão

Foi tentado clonar `https://github.com/cbz20/khtpp.git` para `/tmp/khtpp-research`, em diretório local isolado. A operação falhou antes de baixar qualquer arquivo, com erro de resolução DNS para `github.com` (`Could not resolve host: github.com`). Logo, não foi possível verificar nesta sessão a disponibilidade local de compilador/Eigen nem executar `make`.

Esta falha é uma limitação de conectividade do ambiente de execução, não um erro de compilação do kht++. O upstream permaneceu intacto. A compilação continua pendente e não deve ser descrita como testada.
