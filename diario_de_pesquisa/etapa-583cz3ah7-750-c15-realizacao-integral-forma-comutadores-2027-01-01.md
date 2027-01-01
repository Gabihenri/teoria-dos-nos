# AH.7.750-C15 — realização integral da forma de comutadores

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53125116836`; job `verify` e etapa de verificação concluídos com sucesso).

Esta etapa audita a passagem feita na AH.746 entre a forma abstrata
e os grupos integrais M1–M3.

Para K=H−I, a imagem D=K Z⁴ tem base formada pelas colunas
ativas:
- M1: colunas 1 e 2 (índices 0 e 1);
- M2 e M3: colunas 1 e 4 (índices 0 e 3).

A aplicação de coordenadas φ:Z⁴→Z² definida por K v=D φ(v)
é, respectivamente, φ(v)=(v₁,v₂) para M1 e
φ(v)=(v₁,v₄) para M2/M3. Logo podemos escolher os levantamentos
u₁=e₁ e u₂=e₂ (M1), ou u₁=e₁ e u₂=e₄ (M2/M3).

Para k≥1, escolha y_i=t_{2^{k−1}u_i} e x=t_vg.
A identidade K²=−2K dá
K(2^{k−1}u_i)=2^{k−1}D_i.
Portanto, no quociente central T=2^{k−1}D/2^kD,
[y₁,x]=c₁, [y₂,x]=c₂ e [y₁,y₂]=1.
Isto realiza exatamente
β((a,b,c),(a',b',c'))=(ac'+ca',bc'+cb').
A identidade é matricial e vale para os três modelos e todo k≥1.

Assim, a forma usada em AH.746 e classificada em AH.749 não é
apenas um exemplo abstrato: é a forma de comutadores efetiva dos
normalizadores nos modelos M1–M3. A isometria group tem ordem 24
e é AGL(2,2)≅S₄ para cada modelo.

## Limites

A identificação da forma não prova que todas as suas 24 isometrias
se levantem a automorfismos de N_v. A obstrução/levantamento por
dados centrais permanece o próximo problema. Não se identifica
a colagem original C15 nem se resolve Wh(C15).
