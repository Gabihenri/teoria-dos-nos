# Etapa 219 — Assfericidade da apresentação dos Borromeanos e resolução sobre ZG — 15/12/2026

## 1. Resultado principal

A apresentação de dois relatores da Etapa 213 é assférica. Consequentemente, o complexo de Fox da Etapa 218 é uma resolução livre efetiva do módulo trivial sobre o anel de grupo integral.

    G = <a,b,c | r,s>,
    r = [a,[c,b^-1]],
    s = [b,[a,c^-1]],

com [u,v]=uvu^-1v^-1.

A prova não consiste em inferir assfericidade apenas da igualdade de grupos ou da dimensão cohomológica. Identificamos o complexo de apresentação com uma espinha de dimensão dois do exterior dos Borromeanos.

## 2. A espinha de Wirtinger: por que suprimir uma relação importa

A apresentação de seis geradores da Etapa 186 é

    n1 = m3 m1 m3^-1
    n2 = m1 m2 m1^-1
    n3 = m2 m3 m2^-1
    m2 = n1^-1 n2 n1
    m3 = n2^-1 n3 n2
    m1 = n3^-1 n1 n3.

Ela tem seis geradores e seis relações de cruzamento. O complexo padrão com todas as seis 2-células não é o complexo de espinha que usaremos: sua característica de Euler seria 1−6+6=1, enquanto o exterior compacto do enlace tem característica de Euler zero.

Para um diagrama conectado, a construção de espinha de Wirtinger suprime uma relação de cruzamento redundante. O complexo resultante tem:
- um vértice;
- uma aresta para cada um dos seis geradores;
- cinco 2-células, uma para cada relação de cruzamento não suprimida.

Sua característica de Euler é

    χ = 1 − 6 + 5 = 0,

compatível com o exterior compacto. Mais importante que a contagem, a construção de espinha identifica esse complexo bidimensional, por homotopia, com o exterior do enlace. Anderson descreve explicitamente a construção do complexo de espinha a partir de uma apresentação de Wirtinger e a identificação do complexo de Wirtinger com uma espinha do exterior (dissertação, seção 4.1, pp. 47–48).

**Cuidado lógico:** não afirmamos que apagar uma 2-célula redundante de um complexo arbitrário preserva o tipo de homotopia. Em geral, anexar uma 2-célula por uma palavra já trivial no grupo pode acrescentar uma esfera S² ao tipo de homotopia. Aqui escolhemos desde o início a apresentação de Wirtinger com uma relação de cruzamento suprimida, que é a construção topológica da espinha.

## 3. Escolha concreta da relação suprimida

Suprimimos a relação de cruzamento

    m3 = n2^-1 n3 n2.

Após substituir n1,n2,n3 pelas três primeiras relações, essa relação se torna exatamente R3 da Etapa 186:

    R3 = n2^-1 n3 n2 m3^-1.

As duas relações restantes da segunda linha tornam-se

    R2 = n1^-1 n2 n1 m2^-1,
    R1 = n3^-1 n1 n3 m1^-1.

Ben Aribi–Friedl–Herrmann identificam as três relações R1,R2,R3 com as três relações meridiano-longitude dos Borromeanos e afirmam, pela identidade de Hall–Witt, que qualquer uma das três é consequência das outras duas (Proposição 6.2 e prova). Portanto, omitir R3 preserva a apresentação do grupo.

O conjunto de cinco relações de cruzamento usado para a espinha é, assim,

    n1 = m3 m1 m3^-1
    n2 = m1 m2 m1^-1
    n3 = m2 m3 m2^-1
    m2 = n1^-1 n2 n1
    m1 = n3^-1 n1 n3.

Não se está usando a apresentação de seis relações como se fosse assférica; a espinha é o complexo com cinco relações, com R3 suprimida.

## 4. Eliminação dos geradores auxiliares preserva o tipo de homotopia

Agora aplicamos três transformações de Tietze do tipo gerador-relator:
- substituir n1 por m3 m1 m3^-1 e eliminar o par (n1, relação definidora);
- substituir n2 por m1 m2 m1^-1 e eliminar o par correspondente;
- substituir n3 por m2 m3 m2^-1 e eliminar o par correspondente.

Essas operações são as transformações elementares de apresentação que preservam o tipo de homotopia do complexo de apresentação (adição/remoção de pares célula 1–célula 2, acompanhada de deslizamentos das 2-células restantes).

As duas relações que restam são precisamente R2 e R1, e, por Etapa 213, equivalem às palavras

    r = [a,[c,b^-1]],
    s = [b,[a,c^-1]],

sob a identificação a=m2, b=m1, c=m3, com inversões individuais que não alteram a aplicação de anexação da 2-célula até orientação.

Portanto, o complexo padrão K(r,s) da apresentação de dois relatores é homotopicamente equivalente à espinha de Wirtinger do exterior dos Borromeanos.

## 5. O exterior é assférico

O complemento dos Borromeanos admite uma estrutura hiperbólica completa de volume finito e pode ser decomposto em dois octaedros ideais. A decomposição é registrada, por exemplo, por Hui–Purcell, Lemma 2.3, e por Thurston, seção 3.4.

O recobrimento universal do interior hiperbólico é H³, que é contrátil. O exterior compacto M tem o mesmo tipo de homotopia que o interior. Logo M é assférico.

Como K(r,s) é homotopicamente equivalente a M,

    π_k(K(r,s)) = 0 para todo k ≥ 2.

Em particular,

    π_2(K(r,s)) = 0.

Assim, a apresentação de dois relatores é assférica.

## 6. Consequência: o complexo de Fox é uma resolução sobre ZG

Seja R=ZG. Para a apresentação assférica, o recobrimento universal de K(r,s) é contrátil. Seu complexo celular aumentado é exato:

    0 → R² --d2--> R³ --d1--> R --ε--> Z → 0.

Com módulos livres à direita e a convenção de derivadas de Fox da Etapa 218,

    d1(e_a)=a−1,
    d1(e_b)=b−1,
    d1(e_c)=c−1,

e

    d2(f_r)=e_a D_a(r)+e_b D_b(r)+e_c D_c(r),
    d2(f_s)=e_a D_a(s)+e_b D_b(s)+e_c D_c(s).

A identidade de Fox dá d1d2=0. A assfericidade fornece a exatidão em todos os termos, inclusive a injetividade de d2. Portanto, esta é uma resolução livre de comprimento dois de Z como R-módulo.

Consequências:
- cd(G)≤2 por esta resolução;
- cd(G)=2 pela cota inferior topológica da Etapa 217;
- a resolução celular é finita e explícita, não apenas uma existência abstrata de um K(G,1) bidimensional.

## 7. A filtragem recupera a resolução de Anick

Filtre R=ZG pelo ideal de augmentation I. Dê aos geradores celulares os pesos

    wt(v)=0,  wt(e_a)=wt(e_b)=wt(e_c)=1,
    wt(f_r)=wt(f_s)=3.

O diferencial d1 tem símbolo inicial

    e_a ↦ X,  e_b ↦ Y,  e_c ↦ Z.

Pelo cálculo exato de Fox da Etapa 218, o símbolo inicial de d2 é

    f_r ↦ e_a(YZ−ZY) − e_b ZX + e_c YX,
    f_s ↦ e_a ZY + e_b(ZX−XZ) − e_c XY.

Esses são exatamente os diferenciais da resolução graduada da Etapa 216, sob x=X, y=Y, z=Z:

    0 → A(−3)² → A(−1)³ → A → Z → 0,
    A = gr_I(ZG).

A resolução graduada é exata pelo certificado integral de Anick da Etapa 215 e pela construção da Etapa 216. Aqui identificamos explicitamente sua origem como o complexo graduado associado à resolução celular filtrada sobre ZG.

Não é necessário inferir exatidão do complexo de Fox por convergência de sequência espectral: sua exatidão já vem da assfericidade topológica; a exatidão do graduado vem da mildness integral.

## 8. Classificação das afirmações

**Demonstrado topologicamente:**
1. O complexo de cinco relações de Wirtinger, com R3 suprimida, é a espinha bidimensional do exterior.
2. O exterior dos Borromeanos é assférico por sua geometria hiperbólica.
3. A eliminação dos três geradores auxiliares preserva o tipo de homotopia.
4. O complexo de apresentação de dois relatores é assférico.

**Demonstrado algebricamente:**
1. As derivadas de Fox dão o diferencial celular sobre ZG.
2. A resolução celular aumentada é exata.
3. Seu complexo graduado associado coincide com a resolução de Anick.

**Verificado computacionalmente nas etapas anteriores:**
- substituições de Tietze e palavras R1,R2,R3 (Etapa 186 e script borromean_wirtinger_tietze.py);
- identidades de Hall–Witt e redundância cíclica (Etapa 213);
- seis símbolos iniciais de Fox (Etapa 218 e script borromean_fox_graded_bridge.py).

Os scripts verificam manipulações algébricas finitas; a assfericidade e a existência da espinha são argumentos topológicos, não resultados de teste computacional.

## 9. Referências

- C. Anderson, Splitting Genus of Links With Vanishing Multivariable Alexander Polynomial, dissertação de doutorado, University of Miami, 2020, seção 4.1, pp. 47–48: construção da espinha do exterior a partir de uma apresentação de Wirtinger e discussão da asfericidade para exteriores não-split no contexto tratado.
- F. Ben Aribi, S. Friedl e G. Herrmann, “The leading coefficient of the L²-Alexander torsion”, Annales de l’Institut Fourier 72 (2022), 1993–2035, Proposição 6.2 e prova: apresentação de dois relatores dos Borromeanos, obtenção por Wirtinger e redundância de qualquer uma das três relações meridiano-longitude por Hall–Witt. DOI: 10.5802/aif.3509.
- J. S. Purcell e J. Hui, “On the geometry of rod packings in the 3-torus”, Bulletin of the London Mathematical Society 56 (2024), Lemma 2.3 e referências ali citadas: decomposição do complemento dos Borromeanos em dois octaedros ideais e estrutura hiperbólica. DOI: 10.1112/blms.12993.
- W. P. Thurston, The Geometry and Topology of Three-Manifolds, seção 3.4: estrutura hiperbólica do complemento dos Borromeanos.

Bibliografia preliminar e não exaustiva.

## 10. Próxima etapa

Etapa 220 — auditar a resolução sobre ZG em detalhe: escrever os seis coeficientes de Fox como elementos explícitos do anel de grupo, verificar a identidade de cadeia diretamente e estudar a filtragem I-adic e a sequência espectral associada. Em particular, investigar se a sequência espectral colapsa no primeiro termo não trivial e quais consequências isso tem para Tor e cohomologia com coeficientes não triviais.
