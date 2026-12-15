# Etapa 432 — geradores primitivos dos núcleos periféricos — 15/12/2026

## Objetivo

Obter representantes explícitos, como ciclos de arestas da fronteira, dos núcleos integrais das três aplicações (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)) calculadas na Etapa 431.

## Método exato

Para cada componente, a aplicação da Etapa 431 é dada por uma linha inteira primitiva (k\colon\mathbb Z^n\to\mathbb Z), pois o gerador da imagem é primitivo. O verificador constrói uma matriz unimodular (U) tal que (kU=(1,0,\ldots,0)). As últimas (n-1) coordenadas identificam exatamente o núcleo inteiro de (k).

As relações das faces triangulares são transportadas por (U^{-1}). A forma normal de Smith da matriz restrita ao núcleo verifica se a rede de relações é saturada e de corank um. Um covetor inteiro primitivo que anula essa rede, junto com uma identidade de Bézout, produz um gerador primitivo do quociente. O gerador é então levantado para uma cadeia explícita de arestas do toro e sua fronteira é verificada exatamente.

## Resultado

A execução do workflow deverá certificar, para cada um dos três componentes:
- a redução unimodular da aplicação;
- o posto e os fatores invariantes da rede de relações no núcleo;
- um gerador primitivo em coordenadas de ciclos fundamentais;
- a cadeia de arestas correspondente, fechada integralmente.

O certificado não chamará esses ciclos de longitudes preferenciais.

## Limites geométricos

Um gerador do núcleo é candidato algébrico à longitude, mas a identificação com longitude preferencial requer marcação geométrica do toro, orientação, identificação do meridiano e normalização por linking zero. Nenhum desses dados será inferido apenas do cálculo homológico. Também não será presumida correspondência entre a ordem combinatória dos toros e os rótulos dos componentes do enlace.

## Arquivos

- Verificador: `scripts/borromean_stage432_primitive_peripheral_kernel_cycles.py`.
- Certificado: `certificados/borromean_stage432_primitive_peripheral_kernel_cycles.json`.
- Workflow: `.github/workflows/borromean-stage432.yml`.

**Classificação inicial:** cálculo algébrico exato dos núcleos em preparação; resultado condicionado à execução.
