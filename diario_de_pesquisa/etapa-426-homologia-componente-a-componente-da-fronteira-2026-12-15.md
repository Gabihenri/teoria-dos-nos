# Etapa 426 — homologia componente a componente da fronteira — 15/12/2026

## Objetivo

Prosseguir da decomposição proposta na Etapa 425 para uma verificação homológica independente de cada componente conexa da fronteira do núcleo compacto. O cálculo usa diretamente o quociente semissimplicial do núcleo, restringindo as matrizes de fronteira a cada componente.

## Método

O verificador:
1. reconstrói os 3496 flags locais e o quociente pelas identificações de faces;
2. extrai as células da fronteira;
3. calcula as componentes conexas do 1-esqueleto;
4. restringe (d_1:C_1\to C_0) e (d_2:C_2\to C_1) a cada componente;
5. calcula os postos por eliminação gaussiana modular exata em (mathbb F_2,mathbb F_3,mathbb F_{1000003}).

Para cada componente, o teste requer (b_0=1,b_1=2,b_2=1) nos três corpos.

## Interpretação correta

Se executado com sucesso, o teste dá evidência computacional robusta de que cada componente tem a homologia de um toro nos três corpos testados. A combinação com orientabilidade e com os cálculos integrais dos links da Etapa 422 fortalece a identificação topológica, mas não substitui Smith normal form integral do complexo de fronteira nem constrói o mapa de inclusão no núcleo.

Os rótulos das componentes são combinatórios. Ainda não há correspondência explícita entre cada componente da fronteira e os rótulos dos três links reconstruídos separadamente.

## Limites

- Não calcula torsão integral de (H_1) por Smith normal form.
- Não calcula (H_1(T_i)\to H_1(M)).
- Não identifica meridianos, longitudes preferenciais ou caminhos-base.
- Não resolve o estado pendente de execução da Etapa 425; este workflow testa diretamente a homologia componente a componente.

## Arquivos

- Verificador: `scripts/borromean_stage426_boundary_component_homology.py`.
- Certificado: `certificados/borromean_stage426_boundary_component_homology.json`.
- Workflow: `.github/workflows/borromean-stage426.yml`.

**Classificação:** teste exato de postos sobre três corpos finitos para os complexos de cadeia de cada componente, condicionado à execução do script; não é ainda uma inclusão periférica.
