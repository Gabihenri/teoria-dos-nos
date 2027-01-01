# AH.7.883 — Composição da ponte SVG com a isotopia da forma normal

**Data:** 01/01/2027  
**Estado:** homologada no escopo declarado; CI `53216800952` concluída com sucesso.  
**Pré-requisitos:** AH.882 (ponte de extremos) e AH.867 (forma normal corrigida com seis extremos fixos), ambos reexecutados na CI.

## Objetivo

Compor a equivalência dos painéis SVG com os representantes PL da forma normal e a isotopia ambiente explícita da forma normal corrigida, obtendo uma fatoração da equivalência entre Before e After através do modelo do Capítulo 33.

## Forma normal corrigida e dados exatos

Após transladar verticalmente os níveis do Capítulo 33 para `z_A=2`, `z_B=1`, `z_C=0`, a transformação ambiente é

`F_t(x,y,z) = (x, y + t(1-4x²)(z-1)(z-2)/2, z)`.

Seu jacobiano tem determinante identicamente 1 e sua inversa é obtida subtraindo o mesmo termo. Nos níveis A e B o fator em z se anula; nos extremos de C, o fator `1-4x²` se anula. Logo, os seis extremos permanecem fixos para todo t.

Para `t=±1/4`, os cruzamentos corrigidos são:
- `x_AB=0`;
- `x_AC=−1/2+sqrt(2)/2` para `t=+1/4`, e `x_AC=1/2−sqrt(2)/2` para `t=−1/4`;
- `x_BC=−1+sqrt(5)/2` para `t=+1/4`, e `x_BC=1−sqrt(5)/2` para `t=−1/4`.

A curva corrigida de C é o gráfico `y=−x+t(1−4x²)`. Sua derivada é não positiva em `[-1/2,1/2]` e estritamente negativa no interior, de modo que o arco é simples e permanece entre os extremos `y=±1/2`. A CI verifica que os dois cruzamentos algébricos estão exatamente na curva e que coincidem com os marcos do representante PL de AH.871.

## Identificação dos representantes PL e da forma analítica

Para cada painel, AH.882 identifica o arco SVG com o representante PL de AH.871 por isotopias de disco individuais, relativas à fronteira, estendidas em faixas de altura disjuntas. O representante PL e o arco analítico corrigido de C são arcos próprios simples no mesmo retângulo e têm os mesmos extremos; A e B coincidem com os arcos retilíneos da forma normal. Pelo teorema de isotopia de arcos no disco, os representantes PL podem ser relacionados aos arcos analíticos corrigidos por isotopias individuais relativas à fronteira. As alturas distintas permitem novamente estender essas isotopias sem interferência entre fios.

## Fatoração resultante

A composição é:

1. SVG Before → representante PL da forma normal em `t=+1/4` (AH.882);
2. representante PL → forma normal analítica corrigida em `t=+1/4` (isotopia individual de C; A e B coincidem);
3. forma normal corrigida em `t=+1/4` → forma normal corrigida em `t=−1/4` (isotopia ambiente explícita AH.867, com extremos fixos);
4. forma normal analítica corrigida em `t=−1/4` → representante PL em `t=−1/4` (isotopia inversa de arcos);
5. representante PL → SVG After (inversa da ponte AH.882).

Todas as etapas preservam os seis extremos marcados. As isotopias individuais de disco são estendidas em faixas de altura disjuntas; a isotopia central da forma normal é a transformação ambiente explícita acima. Assim, a composição fornece uma isotopia ambiente do tangle entre os dois painéis SVG, relativa aos seis extremos, fatorada através da forma normal corrigida do Capítulo 33.

## Verificação e limites

CI `53216800952` (success) reexecutou AH.882 e AH.867 e verificou o jacobiano, a inversa, a fixação dos seis extremos, as raízes algébricas dos cruzamentos e a monotonicidade do arco C.

A ponte de arcos usa o teorema PL de isotopia de arcos no disco; a CI verifica suas hipóteses geométricas, não calcula explicitamente cada homeomorfismo isotópico do disco. O resultado é uma fatoração por isotopia ambiente, não uma conjugação ponto a ponto entre parametrizações e não um único homeomorfismo planar dos três traços. A obstrução AH.861 permanece correta.

**Conclusão:** os diagramas Before e After do TN-V-008 estão relacionados por uma isotopia ambiente relativa aos seis extremos, e essa equivalência pode ser fatorada através da forma normal corrigida do Capítulo 33. O certificado é uma combinação de verificações exatas e do teorema PL de isotopia de arcos; não deve ser descrito como uma fórmula explícita única para a isotopia composta.

## Retificação de verificação AH.882–883

A revisão final tornou explícita no verificador AH.882 a monotonicidade estrita da coordenada x em cada arco-alvo PL; isso sustenta diretamente a simplicidade dos representantes-alvo. A CI AH.882 foi reexecutada em `53217136637` (success), e AH.883 foi reexecutada em `53217136631` (success), ambas no commit `e65961d9`. A AH.883 também confirma a monotonicidade da curva analítica corrigida C no interior de `[-1/2,1/2]`, os marcos algébricos AC/BC e a fixação dos seis extremos pelo cisalhamento corrigido. A fatoração registrada acima permanece válida no escopo declarado.
