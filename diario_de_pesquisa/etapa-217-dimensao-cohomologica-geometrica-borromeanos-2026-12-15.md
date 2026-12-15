# Etapa 217 — Dimensão cohomológica e geométrica do grupo dos Borromeanos — 15/12/2026

## 1. Resultado principal

Seja B o enlace dos Borromeanos, M=S^3\int N(B) seu exterior compacto e G=pi_1(M). Provamos por uma via topológica independente da mildness que

    cd(G) = gd(G) = 2.

Aqui cd é a dimensão cohomológica integral e gd é a dimensão geométrica, isto é, a menor dimensão de um modelo CW para K(G,1).

## 2. O exterior é um K(G,1) tridimensional com bordo

O complemento dos Borromeanos admite uma estrutura hiperbólica completa de volume finito. Hui–Purcell, Lemma 2.3, descreve sua decomposição em dois octaedros ideais; a geometria hiperbólica é também registrada em Theorem 2.5 e referências ali citadas.

O recorte de vizinhanças horobólicas das três cúspides produz um núcleo compacto M, com interior homeomorfo ao complemento hiperbólico. O recorte não altera o tipo de homotopia. Como o recobrimento universal do interior hiperbólico é H^3, que é contrátil, M é asférico e

    M ≃ K(G,1).

O bordo tem três componentes toroidais:

    ∂M = T_1^2 ⊔ T_2^2 ⊔ T_3^2.

Referência geométrica: Hui–Purcell, “On the geometry of rod packings in the 3-torus”, Bulletin of the London Mathematical Society 56 (2024), Lemmas 2.3–2.4 e Theorem 2.5, DOI 10.1112/blms.12993.

## 3. Cota superior para cd(G)

Brown, Cohomology of Groups, Proposition VIII.8.1, afirma: se Y é uma variedade d-dimensional que é K(Γ,1), então cd(Γ) ≤ d, com igualdade se e somente se Y é fechada (compacta e sem bordo).

Uma formulação explícita aparece em Contreras Peruyero–Suárez-Serrato, Proposition 2.19, “Asymptotic dimension and geometric decompositions in dimensions 3 and 4”, Journal of the Australian Mathematical Society 119 (2025), 176–201, DOI 10.1017/S1446788725000072.

Aplicando a M, que é uma 3-variedade K(G,1) compacta e com bordo não vazio,

    cd(G) ≤ 3,

e a igualdade cd(G)=3 é impossível porque M não é fechada. Como cd(G) é inteiro,

    cd(G) ≤ 2.

A hipótese K(G,1) é essencial; não bastaria apenas saber que M é uma 3-variedade com bordo.

## 4. Cota inferior para cd(G): os subgrupos periféricos

Cada extremidade cuspidal de uma variedade hiperbólica orientável de volume finito tem seção transversal um toro T_i^2. O estabilizador da cúspide no grupo de deck é um grupo parabólico máximo de posto dois, isomorfo a Z^2. A inclusão da seção toroidal induz uma injeção

    pi_1(T_i^2) ≅ Z^2 ↪ G.

Uma formulação precisa deste fato para truncações de variedades hiperbólicas aparece na Proposição 3.5(2) de “Orders of elements in finite quotients of Kleinian groups”: a inclusão de cada toro de bordo em M induz injeção em pi_1(M), com imagem um subgrupo parabólico máximo de posto dois.

A dimensão cohomológica é monotônica para subgrupos. Como cd(Z^2)=2,

    cd(G) ≥ cd(Z^2) = 2.

Juntando com a cota superior:

    **cd(G)=2.**

A cota inferior também mostra por que não poderíamos melhorar o resultado para dimensão um: o grupo contém Z^2 e, portanto, não é livre.

## 5. Dimensão geométrica: existência de modelo bidimensional

Usamos o teorema topológico padrão de que toda variedade compacta, conexa, de dimensão três e com bordo não vazio tem o tipo de homotopia de um complexo CW finito de dimensão no máximo dois; equivalentemente, admite uma espinha bidimensional.

Uma referência expositiva com a formulação geral “compact n-manifold with nonempty boundary ≃ finite (n−1)-dimensional CW complex” é M. Powell, “CW Structures, Triangulations, and Handle Structures on Manifolds”, Theorem 3.16 (para n≤3). Também se pode consultar C. McA. Gordon, “On spines of 3-manifolds with boundary”, Journal of the Australian Mathematical Society 55 (1993), 132–136.

Aplicado a M, esse teorema fornece um complexo finito X de dimensão ≤2 com X≃M. Como M é K(G,1), X também é K(G,1). Portanto,

    gd(G) ≤ 2.

Sempre vale cd(G)≤gd(G), logo, usando a seção anterior,

    2 = cd(G) ≤ gd(G) ≤ 2.

Concluímos

    **gd(G)=cd(G)=2.**

Isto não significa que a variedade hiperbólica tenha dimensão dois. Significa que seu tipo de homotopia — e, portanto, um classifying space para G — admite modelo bidimensional.

## 6. Independência da prova algébrica

A demonstração desta etapa não usa:
- a apresentação mild de Anick;
- a álgebra de Lie graduada;
- a resolução de módulos da Etapa 216;
- a série de Hilbert ou os ranks de Witt.

Ela usa somente:
1. a geometria hiperbólica finita-volume do exterior dos Borromeanos;
2. o fato de que o exterior compacto é um K(G,1) com bordo toroidal;
3. a proposição de Brown sobre cd de variedades K(G,1);
4. a injeção dos subgrupos periféricos Z^2;
5. a existência de espinha bidimensional para 3-variedades compactas com bordo.

Assim, temos duas rotas independentes que chegam a resultados homológicos compatíveis: a mildness controla o graduado integral do anel de grupo; a topologia do exterior determina a dimensão cohomológica ordinária e a dimensão geométrica do grupo.

## 7. Quadro de resultados

| Objeto | Resultado | Fundamentação |
|---|---|---|
| Exterior compacto M | K(G,1), dimensão 3, bordo 3 toros | Geometria hiperbólica e cúspides |
| cd(G) ≤ 2 | Provado | Brown VIII.8.1 |
| cd(G) ≥ 2 | Provado | Subgrupo periférico Z² |
| cd(G) | **2** | Cotas superior e inferior |
| gd(G) ≤ 2 | Provado | Espinha bidimensional |
| gd(G) | **2** | cd(G)≤gd(G) e cotas |

## 8. Referências

- K. S. Brown, Cohomology of Groups, Graduate Texts in Mathematics 87, Springer, 1982, Proposition VIII.8.1.
- C. O. Y. Hui e J. S. Purcell, “On the geometry of rod packings in the 3-torus”, Bulletin of the London Mathematical Society 56 (2024), 1291–1309, DOI: 10.1112/blms.12993.
- H. Contreras Peruyero e P. Suárez-Serrato, “Asymptotic dimension and geometric decompositions in dimensions 3 and 4”, Journal of the Australian Mathematical Society 119 (2025), 176–201, DOI: 10.1017/S1446788725000072.
- M. Powell, “CW Structures, Triangulations, and Handle Structures on Manifolds”, Theorem 3.16.
- C. McA. Gordon, “On spines of 3-manifolds with boundary”, Journal of the Australian Mathematical Society 55 (1993), 132–136.
- “Orders of elements in finite quotients of Kleinian groups”, Proposition 3.5(2), para a injeção dos subgrupos periféricos em variedades hiperbólicas.

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 218 — comparar a resolução graduada de Anick da Etapa 216 com a resolução celular da espinha bidimensional do exterior. O objetivo é construir o elo explícito entre os módulos sobre ZG e a álgebra graduada gr(ZG), sem confundir as duas categorias nem supor que uma resolução graduada seja automaticamente uma resolução sobre ZG.
