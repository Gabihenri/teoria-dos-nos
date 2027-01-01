# AH.7.753-C15 — módulo das torções centrais

**Data:** 2027-01-01  
**Estado:** CI pendente.

Seja N=N_v, Z=Z(N), V=N/Z e T=[N,N]≅C₂².
Para cada homomorfismo φ:V→T, a transformação que fixa Z e
envia cada levantamento x_u para x_u φ(u) preserva quadrados
e comutadores, pois T é central e tem expoente 2. Assim
H=Hom(V,T)≅C₂⁶ é um subgrupo de automorfismos centrais,
isomorfo ao grupo aditivo de seis bits.

Se um automorfismo induz (A,B) em (V,T), a conjugação sobre H
é a representação
(g·φ)(u)=B φ(A⁻¹u).
A AH.751 fornece a imagem G: S₄ para M1 em todo k e para M2/M3
quando k≥2; D₈ para M2/M3 em k=1. O verificador desta etapa
reproduz G e audita a ação nos 64 elementos de H, incluindo a
lei de ação e as órbitas.

Há, portanto, uma sequência exata
1 → H → K → K_c → 1 e 1 → K → Aut(N) → G → 1,
onde K é o núcleo da ação em (V,T) e K_c é a imagem residual
dos automorfismos de centro descritos na AH.752. Não se afirma
que essas extensões cindem. A AH.752 mostra que K contém mais
do que H; por isso não seria correto escrever 1→H→Aut(N)→G→1.

## Limites

A etapa classifica a ação de G sobre o subgrupo H, não a extensão
integral completa K nem o grupo Out(N). Escopo: normalizador
canônico B₀ nos modelos auxiliares M1–M3. Não identifica a
colagem original C15.
