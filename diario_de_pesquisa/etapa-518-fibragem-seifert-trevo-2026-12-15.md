# Etapa 518 — fibragem de Seifert do complemento do trevo — 15/12/2026

## Objetivo

Construir uma descrição geométrica da fibragem de Seifert do complemento do nó trevo, relacionando a ação de círculo em (S^3), a base orbifold (D^2(2,3)) e a apresentação do grupo fundamental.

## Modelo geométrico

Identifique (S^3) com
[
{(z_1,z_2)in\mathbb C^2:|z_1|^2+|z_2|^2=1}.
]
A ação de (S^1) dada por
[
\lambda\cdot(z_1,z_2)=(\lambda^2z_1,\lambda^3z_2),\qquad |\lambda|=1,
]
tem órbitas circulares. Como (gcd(2,3)=1), uma órbita genérica tem estabilizador trivial. Nas órbitas dos eixos coordenados, os estabilizadores têm ordens 2 e 3. Uma órbita regular é um toro-nó do tipo (2,3), isto é, o trevo ou sua imagem espelhada conforme as convenções de orientação.

Ao remover uma vizinhança tubular de uma órbita regular, a fibragem restringe-se ao exterior do trevo. A base é um disco com dois pontos cônicos de ordens 2 e 3:
[
B=D^2(2,3).
]

## Grupo fundamental e fibra regular

Se (h) representa a fibra regular e (u,v) representam laços em torno dos dois pontos excepcionais, uma apresentação compatível, com convenção de orientação escolhida, é
[
\pi_1(E)=\langle u,v,h\mid [h,u]=[h,v]=1, u^2=h, v^3=h\rangle.
]
Eliminando (h), recuperamos
[
\pi_1(E)=\langle u,v\mid u^2=v^3\rangle.
]
Assim, (h=u^2=v^3) é central. O quociente pelo subgrupo da fibra regular é
[
\pi_1^{\mathrm{orb}}(B)=C_2*C_3.
]

As escolhas de orientações e de seções podem alterar os expoentes das relações de Seifert. A apresentação acima fixa uma convenção algébrica coerente com a apresentação do trevo usada nas etapas anteriores; não se pretende aqui determinar os invariantes normalizados completos de Seifert.

## Característica de Euler orbifold

Para o disco com dois pontos cônicos:
[
\chi_{\mathrm{orb}}(B)=1-(1-1/2)-(1-1/3)=-1/6.
]
A característica negativa indica uma estrutura orbifold hiperbólica na base. Isso é compatível com o quociente (C_2*C_3), isomorfo ao grupo modular (PSL(2,\mathbb Z)).

## Verificador e limites

`scripts/trefoil_seifert_stage518.py` verifica as relações da apresentação com a fibra regular, a eliminação de (h), os estabilizadores da ação ponderada e a característica de Euler orbifold. São verificações algébricas exatas; não constituem, isoladamente, uma prova topológica da classificação da fibragem. A identificação geométrica decorre da ação ponderada descrita acima.

## Bibliografia preliminar

- D. Rolfsen, *Knots and Links*, torus knots e fibragens de Seifert.
- W. Jaco, *Lectures on Three-Manifold Topology*, espaços de Seifert.
- P. Orlik, *Seifert Manifolds*, invariantes e estruturas de Seifert.

Referências preliminares; edição, páginas e convenções devem ser conferidas antes de citação formal. Nenhuma alegação de originalidade ou prioridade.

## Homologação

Aguardar CI.
