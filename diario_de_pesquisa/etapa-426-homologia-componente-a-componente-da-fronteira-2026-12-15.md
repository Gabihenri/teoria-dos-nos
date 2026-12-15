# Etapa 426 — homologia componente a componente da fronteira — 15/12/2026

## Objetivo

Verificar a homologia de cada componente conexa da fronteira do núcleo compacto, usando diretamente o quociente semissimplicial e as matrizes de bordo.

## Método

O verificador reconstrói os 3496 flags locais, aplica as identificações das faces coladas, extrai o subcomplexo de fronteira e calcula as componentes conexas do 1-esqueleto. Em cada componente, restringe (d_1:C_1\to C_0) e (d_2:C_2\to C_1), calculando os postos por eliminação gaussiana modular exata em (mathbb F_2,mathbb F_3,mathbb F_{1000003}).

## Resultado observado

A execução GitHub Actions **49526619038** terminou com sucesso; job `verify-stage426`, conclusão `success`. O log registra:

| Componente combinatória | V | E | F | (chi) | Betti nos três corpos |
|---|---:|---:|---:|---:|---|
| 1 | 12 | 36 | 24 | 0 | (1,2,1) |
| 2 | 72 | 216 | 144 | 0 | (1,2,1) |
| 3 | 12 | 36 | 24 | 0 | (1,2,1) |

Para os componentes 1 e 3, os postos de (d_1,d_2) são (11,23); para o componente 2, (71,143). Os resultados coincidem nos corpos (mathbb F_2,mathbb F_3,mathbb F_{1000003}).

**Correção da expectativa anterior:** a Etapa 425 havia registrado como expectativa três componentes de (32,96,64) células. A execução desta etapa mostra que essa distribuição era incorreta: as contagens reais são (12,36,24), (72,216,144), (12,36,24). Portanto, não se deve usar a simetria de contagens celulares como premissa. A conclusão que os dados sustentam é que há três componentes conexas e que cada uma tem homologia de toro nos três corpos testados.

## Interpretação e limites

A homologia calculada é a homologia de toro em três corpos finitos, não uma classificação integral completa. Não foi calculada a forma normal de Smith do complexo de fronteira; portanto, não se exclui toda torsão integral. A Etapa 422 fornece certificados integrais separados para os links abstratos, mas ainda falta uma identificação celular explícita entre eles e estas componentes da fronteira.

Também não foi calculada a aplicação (H_1(T_i;mathbb Z)\to H_1(M;mathbb Z)), nem identificados meridianos, longitudes preferenciais ou caminhos-base.

## Arquivos

- Verificador: `scripts/borromean_stage426_boundary_component_homology.py`.
- Certificado: `certificados/borromean_stage426_boundary_component_homology.json`.
- Workflow: `.github/workflows/borromean-stage426.yml`.
- Execução: https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49526619038

**Classificação:** homologia componente a componente verificada computacionalmente sobre três corpos finitos; não é ainda cálculo da inclusão periférica em homologia integral.
