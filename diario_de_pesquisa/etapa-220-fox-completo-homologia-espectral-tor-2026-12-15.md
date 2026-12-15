# Etapa 220 — Derivadas de Fox completas, homologia trivial e espectral de Tor — 15/12/2026

## 1. Objetivo

Partimos da resolução livre de comprimento dois sobre R=ZG estabelecida na Etapa 219, para

    G = <a,b,c | r,s>,
    r = [a,[c,b^-1]],
    s = [b,[a,c^-1]],

com [u,v]=uvu^-1v^-1.

Nesta etapa:
1. escrevemos os seis coeficientes de Fox como elementos explícitos de ZF(a,b,c), logo também de ZG;
2. verificamos as identidades de Fox e a identidade de cadeia;
3. calculamos homologia e cohomologia com coeficientes triviais;
4. isolamos precisamente o que a filtragem de augmentation permite afirmar sobre a sequência espectral de Tor;
5. damos o complexo de cochains para qualquer módulo à direita, sem supor que a representação seja trivial.

## 2. Convenção e palavras dos relatores

Usamos letras maiúsculas para inversos: A=a⁻¹, B=b⁻¹, C=c⁻¹. A derivada de Fox à direita satisfaz

    w−1 = (a−1)D_a(w)+(b−1)D_b(w)+(c−1)D_c(w),
    D_i(uv)=D_i(u)v+D_i(v),
    D_i(g_j)=δ_ij,
    D_i(g_j⁻¹)=−δ_ij g_j⁻¹.

As palavras reduzidas são

    r = acBCbABcbC,
    s = baCAcBCacA.

Todos os produtos abaixo são produtos no anel de grupo; não se pode comutar nem reordenar os fatores.

## 3. Os seis coeficientes exatos

A derivação termo a termo, somando os sufixos das letras positivas e os sufixos precedidos pela inversa para letras negativas, fornece:

    D_a(r) = cBCbABcbC − ABcbC,

    D_b(r) = −BCbABcbC + ABcbC − BcbC + C,

    D_c(r) = BCbABcbC − CbABcbC + bC − C,

e

    D_a(s) = CAcBCacA − AcBCacA + cA − A,

    D_b(s) = aCAcBCacA − BCacA,

    D_c(s) = −CAcBCacA + BCacA − CacA + A.

Estas são identidades exatas em ZF(a,b,c), antes de impor r=s=1. Sua imagem em ZG fornece o diferencial celular da resolução.

A verificação independente do script anexo confirma as duas identidades de Fox completas, não apenas seus símbolos de menor grau. Como consequência,

    (a−1)D_a(r)+(b−1)D_b(r)+(c−1)D_c(r)=r−1,
    (a−1)D_a(s)+(b−1)D_b(s)+(c−1)D_c(s)=s−1.

Em ZG, r=s=1, portanto d₁d₂=0.

## 4. Augmentations e coeficientes triviais

Seja ε:ZG→Z a augmentação. Cada um dos seis coeficientes tem augmentação zero:

    ε(D_i(r))=ε(D_i(s))=0, para i=a,b,c.

Isso também segue diretamente da soma dos coeficientes inteiros em cada expressão acima. Além disso, ε(a−1)=ε(b−1)=ε(c−1)=0.

Tensorizando a resolução celular à direita com o módulo trivial à esquerda Z, obtemos o complexo

    0 → Z² --0--> Z³ --0--> Z → 0.

Logo

    H_0(G;Z)=Z,
    H_1(G;Z)=Z³,
    H_2(G;Z)=Z²,
    H_i(G;Z)=0 para i≥3.

O cálculo coincide com a homologia do exterior dos Borromeanos. Pela dualidade de Alexander, para um enlace de três componentes em S³, H₁ do complemento tem posto 3 e H₂ tem posto 2. A apresentação celular permite ver os mesmos grupos diretamente pelo complexo de Fox. A cohomologia trivial também é

    H⁰(G;Z)=Z,
    H¹(G;Z)=Z³,
    H²(G;Z)=Z²,
    H^i(G;Z)=0 para i≥3.

A coincidência entre homologia do grupo e do exterior usa a assfericidade já demonstrada na Etapa 219.

## 5. Coeficientes não triviais: complexo explícito

Seja N um módulo à direita sobre R=ZG. Aplicando Hom_R(−,N) à resolução, obtemos

    0 → N --δ⁰--> N³ --δ¹--> N² → 0,

com

    δ⁰(n) = (n(a−1), n(b−1), n(c−1)),

e

    δ¹(n_a,n_b,n_c) =
      (n_a D_a(r)+n_b D_b(r)+n_c D_c(r),
       n_a D_a(s)+n_b D_b(s)+n_c D_c(s)).

As seis expressões da seção 3 tornam δ¹ inteiramente explícita para qualquer representação de G em N. Assim,

    H⁰(G;N)=ker δ⁰,
    H¹(G;N)=ker δ¹ / im δ⁰,
    H²(G;N)=coker δ¹.

Esta é uma fórmula computável: dada uma representação por matrizes A,B,C, substituem-se a,b,c pelas matrizes e A,B,C pelas inversas, respeitando a ordem dos produtos. A condição de representação é precisamente que r(A,B,C)=s(A,B,C)=I.

Não calculamos nesta etapa um exemplo específico de representação não trivial; fazê-lo exige escolher um módulo e seu anel de coeficientes. Não há uma resposta única para H^i(G;N) sem essa escolha.

## 6. Filtragem de augmentation e página de Tor

A resolução da Etapa 219 é filtrada pelas potências do ideal I=ker ε, com deslocamentos 0,1,3 nos graus celulares. Como os relatores começam em peso 3, os coeficientes de Fox começam em I². O complexo graduado associado é exatamente a resolução de Anick da Etapa 216.

Portanto, a página de Tor calculada na Etapa 216 é

    Tor_0^A(Z,Z) = Z       em grau interno 0,
    Tor_1^A(Z,Z) = Z³      em grau interno 1,
    Tor_2^A(Z,Z) = Z²      em grau interno 3,
    Tor_i^A(Z,Z) = 0       para i≥3,

com polinômio bigraduado

    P_A(u,t)=1+3ut+2u²t³.

A teoria de complexos filtrados/bar de álgebras aumentadas constrói, sob hipóteses apropriadas de filtragem e convergência, uma sequência espectral cujo termo inicial é Tor sobre a álgebra graduada e cujo limite é o graduado de Tor sobre a álgebra filtrada. May, seção I.5, desenvolve essa construção e explicita as hipóteses técnicas.

**Limite de alcance nesta etapa:** não afirmamos que a sequência espectral integral para o anel de grupo não completado ZG converge automaticamente. As hipóteses de completude/separação e finitude precisam ser verificadas para a filtragem I-adic concreta; a resolução finita, por si só, não substitui essa verificação.

Há, contudo, uma comparação independente e forte: a homologia do grupo já foi calculada topologicamente e pelo complexo de Fox, e seus postos são exatamente 1,3,2 nas dimensões 0,1,2. Se uma versão convergente da sequência espectral acima for estabelecida, esses postos coincidentes forçam o desaparecimento de todos os diferenciais: a página de Tor graduada já tem os mesmos postos totais que o limite, e todos os grupos nela são livres abelianos. Isso é uma consequência condicional da convergência, não uma prova dela.

## 7. O que ficou demonstrado

**Exato:**
1. As seis derivadas de Fox em ZF(a,b,c).
2. As identidades de Fox e d₁d₂=0.
3. O complexo de homologia com coeficientes triviais é zero nas diferenciais.
4. H₀=Z, H₁=Z³, H₂=Z², sem torção.
5. O complexo de cochains para qualquer módulo à direita N.

**Estrutural, mas ainda condicional:**
- A página de Tor graduada é conhecida e coincide em postos com a homologia integral do grupo.
- O colapso de uma sequência espectral de Tor para ZG depende de provar sua convergência sob a filtragem escolhida.

## 8. Referências

- J. P. May, *A general algebraic approach to Steenrod operations*, seção I.5, “A spectral sequence”: construção de sequências espectrais para álgebras aumentadas filtradas e hipóteses para identificar o termo limite com o graduado da cohomologia. Texto disponível no site do autor.
- F. Ben Aribi, S. Friedl e G. Herrmann, “The leading coefficient of the L²-Alexander torsion”, Annales de l’Institut Fourier 72 (2022), Proposição 6.2: apresentação de dois relatores do grupo dos Borromeanos. DOI: 10.5802/aif.3509.
- *Cup-one algebras and 1-minimal models*, 2025, discussão dos complementos de enlaces: para enlace com n componentes, H¹ do complemento é Zⁿ e H² é Zⁿ⁻¹; inclui os Borromeanos como caso n=3.
- R. H. Fox, “Free differential calculus. I. Derivation in the free group ring”, Annals of Mathematics 57 (1953), 547–560.

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 221 — escolher uma representação não trivial concreta do grupo dos Borromeanos e calcular H⁰, H¹ e H² com coeficientes locais. Uma primeira opção controlável é uma representação diagonal por caracteres abelianos; outra, mais informativa, é a representação regular de um quociente finito não abeliano. Em ambos os casos, a avaliação das seis derivadas de Fox será feita exatamente.
