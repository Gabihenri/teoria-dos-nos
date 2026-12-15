# Etapa 432 — geradores primitivos dos núcleos periféricos — 15/12/2026

## Objetivo

Obter representantes explícitos, como ciclos de arestas da fronteira, dos núcleos integrais das três aplicações (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)) calculadas na Etapa 431.

## Método exato

Para cada componente, a aplicação da Etapa 431 é dada por uma linha inteira primitiva (k\colon\mathbb Z^n\to\mathbb Z). O verificador constrói uma matriz unimodular (U) tal que (kU=(1,0,\ldots,0)). As últimas (n-1) coordenadas identificam exatamente o núcleo inteiro de (k).

As relações das faces triangulares são transportadas por (U^{-1}). A forma normal de Smith da matriz restrita ao núcleo verifica que a rede de relações é saturada e de corank um. Um covetor inteiro primitivo que anula essa rede, junto com uma identidade de Bézout, produz um gerador primitivo do quociente. O gerador é levantado para uma cadeia explícita de arestas do toro, cuja fronteira é verificada exatamente.

## Resultado verificado

GitHub Actions [run 49529014540](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49529014540), job `verify-stage432`: **success**.

Em todos os três componentes:
- a linha do mapa tem gcd 1 e admite a redução unimodular (kU=(1,0,\ldots,0));
- a matriz de relações dentro do núcleo tem posto (n-2);
- todos os fatores invariantes não nulos da forma de Smith são 1;
- o quociente do núcleo pelas relações é (mathbb Z);
- o representante levantado é uma cadeia integral fechada.

| Componente | Coordenadas de ciclos da fonte | Fatores de Smith não nulos | Núcleo |
|---|---:|---:|---|
| 1 | 25 geradores; 24 coordenadas no núcleo | 23, todos 1 | (mathbb Z) |
| 2 | 145 geradores; 144 coordenadas no núcleo | 143, todos 1 | (mathbb Z) |
| 3 | 25 geradores; 24 coordenadas no núcleo | 23, todos 1 | (mathbb Z) |

### Ciclos primitivos em arestas da fronteira

As listas abaixo são pares `[id_da_aresta, coeficiente]`, no sistema de identificadores de arestas da fronteira reconstruído pelo verificador:

- Componente 1: `[[40,-1],[45,1],[917,-1],[1386,2],[1392,-1],[1434,-1]]`.
- Componente 2: `[[57,-1],[58,1],[60,1],[63,-1],[67,-1],[72,1],[495,1],[500,-1],[1372,-1],[1796,-1],[1799,1],[3161,1],[3204,-1]]`.
- Componente 3: `[[1788,-1],[1793,1],[2665,-1],[3134,2],[3140,-1],[3182,-1]]`.

Essas cadeias são representantes explícitos de geradores primitivos dos núcleos das aplicações induzidas. Os vetores completos nas coordenadas de ciclos fundamentais da fonte e os certificados de Bézout/Smith estão no JSON.

## Interpretação e limites

Cada núcleo integral é infinito cíclico e está agora representado por um ciclo primitivo explícito. Isso fornece um candidato algébrico à longitude periférica.

**Não afirmamos ainda que esses ciclos sejam as longitudes preferenciais.** Para isso, é preciso identificar geometricamente cada toro e seu meridiano, fixar orientação e normalizar o linking. Também não foi estabelecida a correspondência entre a ordem combinatória dos três toros e os rótulos dos componentes do enlace.

## Auditoria da transcrição da Etapa 431

A Etapa 432 revelou que o certificado arquivado da Etapa 431 continha 147 multiplicadores para o componente 2, apesar de a fonte ter 145 geradores. A lista foi corrigida usando a saída original de 145 entradas recuperada do log da execução aprovada 49528293731. A execução matemática original da Etapa 431 permanece aprovada; a correção foi apenas da transcrição manual do JSON. O verificador da Etapa 432 foi então executado sobre o certificado corrigido.

## Arquivos

- Verificador: `scripts/borromean_stage432_primitive_peripheral_kernel_cycles.py`.
- Certificado: `certificados/borromean_stage432_primitive_peripheral_kernel_cycles.json`.
- Workflow: `.github/workflows/borromean-stage432.yml`.

**Classificação:** núcleos integrais calculados exatamente; geradores primitivos certificados em cadeias combinatórias. Identificação geométrica como longitude preferencial permanece em aberto.
