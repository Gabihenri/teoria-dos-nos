# Investigação histórica de `to_precurve()` no kht++ — 2026-12-14

## Objetivo

Identificar o estado atual da conversão de uma estrutura tipo D sobre a álgebra de Bar–Natan em uma precurva, verificar os pontos em que ela foi desativada e separar fatos observados de explicações ainda desconhecidas. Nenhuma alteração foi feita no repositório externo `cbz20/khtpp`.

## Arquivos inspecionados

Repositório externo: https://github.com/cbz20/khtpp (branch `main`).

- `sources/headers/Complex.h`, blob observado: `5a6bb0d9629787a07b7787d5a75dcde2ea816efa`.
- `sources/modules/Complex.cpp`, blob observado: `ec358eb37d3c7a68aa0abe547d74197d855cd28d`.
- `sources/headers/computations.h`, blob observado: `3eaa708752e041b40a82ea46fa7288735669b588`.
- `sources/modules/Tests.cpp`, blob observado: `11941e6d0e73b558a40a1ff6d8dc057d72098a2e`.

As linhas abaixo referem-se ao conteúdo obtido nesta inspeção da branch `main`; não são garantias de estabilidade entre versões.

## Constatações verificadas

### 1. Declaração desativada

Em `Complex.h`, na especialização `Complex<BNObj,BNMor,Coeff>`, a declaração está comentada:

```cpp
//      Precurve<Coeff> to_precurve() const;
```

### 2. Implementação preservada, mas integralmente comentada

Em `Complex.cpp`, a implementação começa aproximadamente na linha 1948. Ela está contida em um bloco de comentário iniciado antes da função e encerrado após seu corpo (`/* ... */`). Portanto, não integra a compilação normal.

A rotina preservada faz, em linhas gerais:

1. copia o complexo;
2. separa os geradores segundo os dois idempotentes;
3. constrói duas vizinhanças `ArcN` e uma `Precurve`;
4. percorre os diferenciais, escolhendo uma junção de menor comprimento;
5. adiciona junções e matrizes à precurva;
6. executa homotopias unilaterais por `isotopySide`;
7. remove do complexo os componentes tratados;
8. exporta SVGs de depuração durante o procedimento.

O laço tem limite de segurança de 100 iterações. Se o limite for atingido, a implementação imprime uma mensagem de interrupção preventiva.

### 3. Restrição de coeficientes

A implementação contém uma verificação explícita: se `which_coeff(Coeff(0)) == "Z"`, imprime erro de usuário informando que a conversão requer coeficientes em um corpo (`field coefficients`) e retorna a precurva inicial. Assim, não se deve aplicar essa rotina diretamente a coeficientes inteiros e tratar o retorno como uma conversão válida.

### 4. Chamadas desativadas no fluxo de cálculo

Em `computations.h`, a chamada inicial está comentada:

```cpp
//cxBN.to_precurve().to_svg ( file.fullname() + "/precurve_original" );
```

Há também um bloco experimental comentado com uma chamada posterior a `cxBN.to_precurve()`, seguida de verificações e exportações SVG.

O fluxo ativo de quatro pontas continua calculando `cxBNr = cxs.to_BN()`, fazendo verificações/limpeza, formando `cxKhr = cxBNr.cone(1)` e imprimindo `cxKhr`. A impressão experimental de `cxKhr` contém ressalva expressa de que a identificação de curvas e slopes pode confundir componentes racionais com componentes especiais de comprimento 1. Logo, essa saída não deve ser tomada como reconstrução geométrica certificada.

### 5. Testes de precurvas não são testes ativos

Em `Tests.cpp`, a função `Test_Precurves(const int &details)` está dentro de um bloco de comentário. Ela contém exemplos manuais de construção de `ArcN` e `Precurve`, chamadas a `check()`, `sort()`, `to_string()` e `to_svg()`. O cenário ativo dentro da própria função comentada usa dados fixos; isso não constitui evidência de teste automatizado executado pela versão atual.

## Histórico de commits: resultado limitado

Foi feita busca de mensagens de commit no repositório por `to_precurve` e `Precurve`; não foram retornados commits correspondentes. Foram examinados commits com alterações em SVG e reconhecimento de curvas, mas nenhum dos diffs recuperados explica a decisão de comentar a conversão.

**Conclusão histórica:** a desativação é observável no estado atual do código; sua data, autoria e justificativa técnica não foram estabelecidas nesta investigação. A ausência de resultado na busca por mensagens não prova que nunca houve commit relacionado — a busca de mensagens não equivale ao histórico completo de alterações de cada arquivo.

## Consequência para nosso estudo

Não podemos usar `to_precurve()` como ferramenta disponível e validada para reconstruir diretamente as multicurvas de Khovanov de `s_2(0)) ou `s_4(0)`. Tampouco podemos concluir que a implementação histórica esteja correta apenas porque permanece no arquivo.

A relação entre a precurva produzida a partir de `cxBNr` e as componentes especiais extraídas de `cxKhr = cxBNr.cone(1)` ainda precisa ser demonstrada. São objetos em etapas distintas do fluxo; não se deve identificá-los sem um argumento matemático e computacional.

## Próximo plano de teste, sem modificar upstream

1. Trabalhar em cópia isolada/fork local do kht++, sem enviar alterações ao repositório externo.
2. Identificar uma configuração mínima de quatro pontas cujo resultado seja conhecido independentemente.
3. Verificar tipos de coeficientes e pré-condições exigidas pela implementação histórica.
4. Reativar localmente, apenas para experimento, a declaração e a implementação, sem alterar o upstream.
5. Compilar e registrar qualquer erro de compilação ou incompatibilidade de API antes de interpretar resultados.
6. Executar primeiro um caso mínimo associado a `s_2(0)`; comparar `Precurve.check()`, dados algébricos e reconstrução geométrica independente.
7. Somente após validação desse caso considerar `s_4(0)`.
8. Registrar separadamente: compilação, execução, validade estrutural, equivalência geométrica e compatibilidade de graduações.

## Classificação epistemológica

- **Confirmado:** declaração, implementação e chamadas estão comentadas no estado atual inspecionado.
- **Confirmado:** a rotina histórica exige coeficientes em um corpo e tem limite preventivo de 100 iterações.
- **Confirmado:** os exemplos de `Test_Precurves` estão comentados e não são evidência de testes ativos.
- **Não demonstrado:** motivo, data e commit que desativaram a rotina.
- **Não demonstrado:** que a rotina histórica compile ou funcione na versão atual.
- **Não demonstrado:** que a precurva obtida de `cxBNr` represente diretamente as componentes especiais de `cxKhr`.
- **Não demonstrado:** equivalência geométrica ou bigraduada sob (D_0) para `s_4(0)`.

## Referências de código

- [Complex.h](https://github.com/cbz20/khtpp/blob/main/sources/headers/Complex.h)
- [Complex.cpp](https://github.com/cbz20/khtpp/blob/main/sources/modules/Complex.cpp)
- [computations.h](https://github.com/cbz20/khtpp/blob/main/sources/headers/computations.h)
- [Tests.cpp](https://github.com/cbz20/khtpp/blob/main/sources/modules/Tests.cpp)
