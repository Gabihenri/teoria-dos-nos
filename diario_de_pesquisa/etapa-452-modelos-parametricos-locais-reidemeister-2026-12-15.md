# Etapa 452 — modelos paramétricos locais dos movimentos de Reidemeister — 15/12/2026

## Objetivo

Unificar os movimentos I, II e III em modelos locais explícitos de filmes de diagramas, completando a lacuna identificada na construção do Tipo I. A auditoria usa fórmulas exatas para localizar os eventos singulares, contar os cruzamentos projetados e verificar que as curvas espaciais não se atravessam.

A etapa complementa, mas não substitui, as provas suave e PL já registradas em `fundamentos/02` e `fundamentos/03`.

## 1. Movimento I: modelo explícito de nascimento de uma volta

Considere, para (s) em um intervalo pequeno e (t) próximo de zero,

[
K_t(s)=(s^2-t, s(s^2-t), s)subsetmathbb R^3.
]

Sua projeção no plano (xy) é

[
p_t(s)=(s^2-t, s^3-st).
]

A curva espacial é sempre injetiva porque sua terceira coordenada é (s). Logo, o evento é exclusivamente projetivo.

Para encontrar pontos duplos, sejam (u
e v) parâmetros com (p_t(u)=p_t(v)). A igualdade das primeiras coordenadas fornece

[
u^2-v^2=(u-v)(u+v)=0,
]

portanto (v=-u). A igualdade das segundas coordenadas torna-se

[
2u(u^2-t)=0.
]

Como (u
e v), temos (u
e0), e assim (t=u^2>0). Consequentemente:

- se (t<0), não há cruzamento projetado;
- se (t=0), há a cúspide semicúbica (p_0(s)=(s^2,s^3));
- se (t>0), há exatamente um ponto duplo, com parâmetros (u=sqrt t) e (v=-sqrt t).

A derivada projetada é (p'_t(s)=(2s,3s^2-t)). No ponto duplo, o determinante das tangentes ordenadas é

[
det(p'_t(sqrt t),p'_t(-sqrt t))=8t^{3/2}
e0.
]

O cruzamento é transversal. Como (z=s), o ramo de parâmetro (+sqrt t) passa por cima do ramo de parâmetro (-sqrt t). O subarco entre esses dois parâmetros forma a volta com um cruzamento, isto é, o modelo local de Reidemeister I.

## 2. Movimento II: nascimento de dois cruzamentos

Considere os arcos espaciais

[
C_0(s)=(s,0,1),qquad C_1(r;t)=(r,r^2-t,0).
]

As interseções das projeções satisfazem (s=r) e (r^2=t). Portanto há dois cruzamentos para (t>0), uma tangência para (t=0) e nenhum cruzamento para (t<0).

Para (t>0), os determinantes das tangentes projetadas são (+2sqrt t) e (-2sqrt t), respectivamente: os cruzamentos têm sinais opostos sob a convenção usual compatível com a ordem dos ramos. No espaço, os arcos são disjuntos, pois têm alturas constantes 1 e 0. Este é o filme local de Reidemeister II.

## 3. Movimento III: passagem através de um cruzamento

Considere

[
egin{aligned}
gamma_1(s)&=(s,0,2),\
gamma_2(s)&=(0,s,1),\
gamma_3(s;t)&=(s,s-t,0).
end{aligned}
]

As interseções projetadas dos pares ocorrem em

[
gamma_1capgamma_2:(0,0),quad
gamma_1capgamma_3:(t,0),quad
gamma_2capgamma_3:(0,-t).
]

Em (t=0), os três cruzamentos projetados coincidem. Para (t
e0), são três pontos duplos distintos. Ao longo do ramo móvel (gamma_3), os cruzamentos com (gamma_2) e (gamma_1) ocorrem nos parâmetros (0) e (t). A ordem desses eventos se inverte quando (t) muda de sinal.

As três curvas espaciais permanecem disjuntas porque estão em alturas 2, 1 e 0. Isso fornece o modelo local de Reidemeister III, com a ordem sobre/baixo preservada durante o filme.

## 4. O que foi efetivamente verificado

O verificador da Etapa 452 registra nove checagens: equações do ponto duplo e transversalidade de RI; nascimento, sinais opostos e disjunção espacial de RII; evento triplo, inversão da ordem e disjunção espacial de RIII.

O certificado é uma auditoria algébrica das fórmulas e dos eventos descritos. Não é um verificador formal de toda a prova topológica.

## 5. Resultado da execução

- CI aprovada após reforço do verificador: [GitHub Actions run 49537823111](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49537823111), job `verify-stage452` (ID `152518715575`).
- As nove checagens do certificado passaram: fatorizações e transversalidade de RI; equações de interseção e determinantes opostos de RII; coordenadas de cruzamento e reversão da ordem em RIII. As identidades polinomiais são verificadas com aritmética exata de coeficientes inteiros, sem CAS externo.
- O certificado registra as fórmulas, localizações dos cruzamentos e limites do alcance lógico.

## 6. Limites e próxima lacuna

Os modelos são locais. Para usá-los em um diagrama arbitrário, ainda é necessário estabelecer uma extensão por colar ou função de corte que preserve a fronteira da região de movimento e deixe o restante do diagrama fixo. Em particular, não se deve confundir a existência de um modelo local com a prova de que toda peça PL pode ser normalizada relativamente à fronteira a esse modelo.

A prova suave via genericidade e a prova PL via movimentos triangulares continuam sendo argumentos globais distintos. Esta etapa não altera suas hipóteses nem estende os resultados a embeddings selvagens.

## Arquivos

- Verificador: `scripts/borromean_stage452_local_reidemeister_models.py`
- Certificado: `certificados/borromean_stage452_local_reidemeister_models.json`
- Workflow: `.github/workflows/borromean-stage452.yml`

**Status:** verificado.
