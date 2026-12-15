# Etapa 352 — Quocientes equivariantes em A5 e cohomologia torcida — 15/12/2026

## 1. Busca exaustiva

Foram enumeradas as 216.000 atribuições dos três geradores de G em A5. Os dois relatores foram testados em cada atribuição, e a equivariância foi testada para os vinte elementos tau de ordem 3.

Resultados: 15.060 atribuições satisfazem os relatores; 420 pares (rho,tau) também satisfazem a equivariância. As imagens dos nove geradores de Schreier de K distribuem-se em 140 casos triviais, 40 casos cíclicos de ordem 3 e 240 casos iguais a A5. Assim, foram encontrados quocientes equivariantes não abelianos de K.

## 2. Cohomologia torcida do quociente

Fixe tau em A5 de ordem 3 e alpha(x)=tau*x*tau^-1. A condição de cociclo g*alpha(g)*alpha^2(g)=1 equivale a (g*tau)^3=1. A equivalência g ~ h^-1*g*alpha(h), ao multiplicar por tau, equivale à conjugação ordinária de g*tau.

Os elementos de A5 cujo cubo é 1 são a identidade e os vinte elementos de ordem 3. Estes últimos formam uma única classe de conjugação em A5. Portanto, H^1(C3,A5) tem exatamente duas classes. A classe não trivial é representada por g=tau^-1: é cociclo, mas não é cobordo, pois g*tau=1, enquanto para um cobordo g*tau=h^-1*tau*h tem ordem 3.

O script verifica por enumeração os 21 cociclos e as órbitas de tamanhos 1 e 20 para todos os vinte tau.

## 3. Limite essencial

A classe não trivial em H^1(C3,A5) ainda não foi levantada a H^1(C3,K). Um levantamento k de tau^-1 pode ter norma não trivial no núcleo da representação. É necessário resolver a equação de correção no núcleo. Não há ainda conclusão sobre a cohomologia de K nem sobre a contagem de componentes singulares.

## 4. Certificação

- Script: `scripts/borromean_stage352_A5_equivariant_search.py`
- Certificado: `certificados/borromean_stage352_A5_equivariant_search.json`
- Entradas: certificados das Etapas 340 e 342.
- O script enumera A5, verifica relatores, equivariância, fechamento dos subgrupos de Schreier, não comutatividade e órbitas dos cociclos torcidos.
- A etapa foi incluída no workflow Python.

**Classificação:** quociente simples não abeliano e classe não trivial certificados no quociente; levantamento à cohomologia de K permanece aberto.
