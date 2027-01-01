# AH.7.753-C15 — módulo das torções centrais

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53125665519`; job `verify` e etapa de verificação concluídos com sucesso).

Seja N=N_v, Z=Z(N), V=N/Z e T=[N,N]≅C₂².
Para cada homomorfismo φ:V→T, a transformação que fixa Z e
envia cada levantamento x_u para x_u φ(u) preserva quadrados
e comutadores, pois T é central e tem expoente 2. Assim
H=Hom(V,T)≅C₂⁶ é um subgrupo normal de automorfismos centrais,
com 64 elementos.

Se um automorfismo induz (A,B) em (V,T), a conjugação sobre H
é a representação
(g·φ)(u)=B φ(A⁻¹u).
A AH.751 fornece a imagem G: S₄ para M1 em todo k e para M2/M3
quando k≥2; D₈ para M2/M3 em k=1. O verificador reproduz G
e audita a ação nos 64 elementos de H, verificando a lei de ação
e calculando as órbitas.

As órbitas de H sob G são:
- G≅S₄: tamanhos 1, 3, 4, 6 (duas órbitas), 8 e 12 (três órbitas);
  apenas o mapa zero é fixo.
- G≅D₈: tamanhos 1 (duas órbitas), 2 (três), 4 (dez) e 8 (duas);
  há dois mapas fixos.

A estrutura correta das extensões é:
1 → H → K → C₀ → 1,
1 → K → Aut(N) → G → 1,
onde K é o núcleo da ação em (V,T), e C₀ é a imagem integral
de K em Aut(Z), preservando as classes de quadrados. A redução
de C₀ módulo 2 tem imagem de ordem 8 para M1 em todo k e
para M2/M3 em k≥2; ordem 1 para M2/M3 em k=1. **C₀ é em geral
infinito**; não deve ser confundido com sua imagem residual finita.
A primeira sequência não afirma que se cinde, e a segunda também
não afirma cisão.

## Limites

A etapa classifica a ação de G sobre H, não a extensão integral
completa K nem o grupo Out(N). Escopo: normalizador canônico B₀
nos modelos auxiliares M1–M3. Não identifica a colagem original C15.
