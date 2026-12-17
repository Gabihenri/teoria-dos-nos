# Etapa 583-CZ.3-AH.7.285 — obstrução no nível dos conjuntos de 225 elementos

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## Objetivo
Comparar os déficits consecutivos D225(m) e D224(m), determinar o primeiro limiar positivo e registrar uma auditoria por aritmética inteira exata.

## Definições
\[
D_k(m)=\binom{m}{k}-\sum_{r=2}^{k-2}(k-1-r)\binom{m}{r}.
\]
\[
\Delta_{225}(m)=D_{225}(m)-D_{224}(m)
=\binom{m}{225}-\binom{m}{224}-\sum_{r=2}^{223}\binom{m}{r}.
\]
\[
\frac{\Delta_{225}(m)}{\binom{m}{224}}
=\frac{m-449}{225}-\sum_{r=2}^{223}\frac{\binom{m}{r}}{\binom{m}{224}}.
\]

## Resultado exato
O primeiro limiar positivo é m=672: a diferença é negativa para todo inteiro 225≤m≤671 e positiva em 672. A verificação usa inteiros exatos, sem ponto flutuante.

\[
\Delta_{225}(672)=
157203789727048435223536359655360875044343041277439726235417734923579921044887902345037116768481022853370164779231027432585317702769890080824872503878138242179692175183642996093657105
\]
\[
D_{225}(672)=
1262389327398010834649992488212656924911488178817853304877707229825579128554444009780112131160014359457788749559516754542107029241144129491790114432122401558715199454888181454646380096
\]
O limite condicional em 672 é
\[
\max\{2^{672}-D_{225}(672),3\cdot2^{670}\}
=
19595533242629369746529012278208547583438934642274806920022174023647428160388493752632068106681084828954898227740481325110122548455391543798063856272026980251459390101021106123785817690493398530343729600.
\]

Correção algébrica: a normalização correta inclui o termo -1 proveniente de -C(m,224), portanto o primeiro termo é (m-449)/225, não (m-224)/225. A monotonicidade permanece válida. A monotonicidade normalizada decorre da decomposição: o termo linear cresce estritamente e cada razão binomial de ordem inferior diminui estritamente para m≥225. A CI também verifica produtos cruzados inteiros em m=672,...,687.

## Arquivos e testes
- `scripts/analyze_stage583cz3ah7_285_225set_obstruction.py`
- `scripts/tests/test_stage583cz3ah7_285_225set_obstruction.py`
- `.github/workflows/verify-stage583cz3ah7-285.yml`
- Certificado: `artifacts/ah7285-225set-obstruction.json`

Cinco testes cobrem definição no bordo, identidade da diferença, limiar exaustivo, produtos cruzados e domínio do limite condicional.

## Escopo lógico
**Algébrico:** identidade da diferença dos déficits.  
**Computacionalmente verificável:** sinais inteiros no intervalo finito até o limiar, valor no limiar, limite numérico e produtos cruzados finitos.  
**Monotonicidade geral normalizada:** decorre da fórmula de razões binomiais, para m≥225.  
**Condicional:** μ(G)≤max{2^m−D225(m),3·2^(m−2)} depende dos lemas estruturais e de singleton herdados.  
**Em aberto:** extensão desses lemas, atingibilidade, sharpness, optimalidade e novidade. CI não substitui demonstração matemática.

## Homologação CI
As execuções de integração, validação após o registro e conferência final serão acrescentadas ao índice após a conclusão do workflow. A homologação permanece restrita aos cálculos e testes descritos; não demonstra extensão estrutural, atingibilidade, sharpness, optimalidade ou novidade.

## CI de correção da normalização
- [Execução final](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50010037466) — sucesso; cinco testes, incluindo a identidade normalizada corrigida.
- Artefato: `ah7285-225set-obstruction` (ID `17094839427`); digest SHA-256: `97b8f2491a8726d5ac20efd6ef99148823d1a62d79d88552debb2958ded5b79c`.
- Commit de teste/correção: `3f9399b5f43e81ac473a9e7f9e6a1e574de3b4ee`.
