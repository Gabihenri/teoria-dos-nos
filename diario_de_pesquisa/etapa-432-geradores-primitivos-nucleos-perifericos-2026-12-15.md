# Etapa 432 — geradores primitivos dos núcleos periféricos — 15/12/2026

## Objetivo

Obter representantes explícitos, como ciclos de arestas da fronteira, dos núcleos integrais das três aplicações (H_1(T_i;\mathbb Z)\to H_1(M;\mathbb Z)) calculadas na Etapa 431.

## Método implementado

Para cada componente, a aplicação da Etapa 431 é dada por uma linha inteira primitiva (k\colon\mathbb Z^n\to\mathbb Z), pois o gerador da imagem é primitivo. O verificador constrói uma matriz unimodular (U) tal que (kU=(1,0,\ldots,0)). As últimas (n-1) coordenadas identificam exatamente o núcleo inteiro de (k).

As relações das faces triangulares são transportadas por (U^{-1}). A forma normal de Smith da matriz restrita ao núcleo deve verificar que a rede de relações é saturada e de corank um. Um covetor inteiro primitivo que anula essa rede, junto com uma identidade de Bézout, produz um gerador primitivo do quociente. O gerador é então levantado para uma cadeia explícita de arestas do toro, cuja fronteira é verificada exatamente.

## Estado da execução

O primeiro workflow [49528722089](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49528722089), job `verify-stage432`, falhou. A falha foi uma asserção conceitualmente incorreta: exigia que um representante de classe no quociente fosse ortogonal às relações de faces. Um representante do quociente não precisa satisfazer essa condição; o certificado de primitividade correto é que o covetor primitivo do quociente assume valor 1 no representante.

A asserção foi removida e o verificador corrigido. Commits de correção:
- `232581ca747118bab2988f224ed8ed7ace09a155` — correção do teste de classe no quociente;
- `3d2c06cabdb97c002e5d27e6831ad598c3fe33a0` — versão mais recente do verificador.

Até a última consulta, não havia execução posterior observável para o código corrigido. Portanto, **nenhum gerador de núcleo é declarado certificado nesta etapa**. A execução permanece pendente.

## Limites geométricos

Mesmo após a verificação algébrica, os ciclos serão candidatos algébricos às longitudes, não longitudes preferenciais já identificadas. Isso exige marcação geométrica do toro, orientação, identificação do meridiano e normalização por linking zero. Também não será presumida correspondência entre a ordem combinatória dos toros e os rótulos dos componentes do enlace.

## Arquivos

- Verificador: `scripts/borromean_stage432_primitive_peripheral_kernel_cycles.py`.
- Certificado: `certificados/borromean_stage432_primitive_peripheral_kernel_cycles.json`.
- Workflow: `.github/workflows/borromean-stage432.yml`.

**Classificação:** método algébrico implementado; verificação automatizada ainda pendente após correção de uma falha lógica no teste.
