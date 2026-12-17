# Etapa 583-CZ.3-AH.7.504 — ação de S3 sobre as três fronteiras

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`

## Descoberta estrutural
A igualdade dos totais AH.503 admite uma explicação combinatória. Para uma testemunha válida ((T;e,f,g)), com (e,f\in T), (g\notin T) e (T-f+g) árvore, existem dois mapas:

- (R:(T;e,f,g)\mapsto(T-f+g;e,g,f)), involução;
- (C:(T;e,f,g)\mapsto(T-f+g;g,e,f)), ordem três.

Ambos preservam validade da troca. Sobre a assinatura ((a,b,c)=(|e\cap f|,|e\cap g|,|f\cap g|)), induzem (R(a,b,c)=(b,a,c)) e (C(a,b,c)=(b,c,a)). Esses geradores produzem (S_3). Assim, assinaturas com o mesmo peso de Hamming pertencem à mesma órbita.

## Refinamento tridimensional
Definimos (x=E(W,B)), (y=E(U,W)), (z=E(U,B)). Os mapas induzem:
- (R(x,y,z)=(y,x,z));
- (C(x,y,z)=(y,z,x)).

O verificador testa covariância exata dos histogramas tridimensionais para as oito classes. Isso é mais forte que comparar apenas os totais.

## Arquivos
- Protocolo: `fundamentals/protocol-s3-three-boundary-census.md`
- Verificador: `scripts/verify_stage583cz3ah7_504_s3_boundary_census.py`
- Testes: `scripts/tests/test_stage583cz3ah7_504_s3_boundary_census.py`
- Workflow: `.github/workflows/verify-stage583cz3ah7-504.yml`

## Estatuto e limites
As fórmulas dos mapas são uma demonstração combinatória no espaço de testemunhas válidas; a igualdade dos histogramas tridimensionais no censo finito será verificada computacionalmente. Não é invariante de nós/links.


## Auditoria e correção da rotação

Na auditoria da AH.504 foi corrigida a transformação das coordenadas de fronteira associada a C. Para a nova orientação (U'=B, W'=U, B'=W), a fórmula correta é (C(x,y,z)=(y,z,x)), e não ((z,y,x)). O verificador e o protocolo foram atualizados antes da homologação. A CI deve reexecutar a covariância com a permutação corrigida.
