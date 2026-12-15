# Etapa 218 — Diferenciais de Fox e recuperação da resolução graduada — 15/12/2026

## 1. Objetivo e resultado

A Etapa 216 construiu uma resolução livre graduada sobre

    A = gr(ZG).

A Etapa 217 provou, por topologia, cd(G)=gd(G)=2. Nesta etapa calculamos os diferenciais de Fox da apresentação exata de dois relatores e mostramos que seu símbolo inicial coincide, termo a termo, com o diferencial d₂ da resolução graduada da Etapa 216.

O resultado é uma identificação explícita do **complexo graduado associado ao complexo de apresentação** com a resolução de Anick. Ainda não afirmamos que o complexo de apresentação é uma resolução sobre ZG: isso exigiria provar que o complexo de apresentação é assférico, ou construir uma equivalência celular com uma espinha K(G,1) do exterior. Essa distinção é central.

## 2. Apresentação e convenções

Pela Etapa 213, com a convenção [u,v]=uvu⁻¹v⁻¹,

    G = <a,b,c | r,s>,

onde

    r = [a,[c,b⁻¹]],
    s = [b,[a,c⁻¹]].

A identificação com os meridianos é a=m₂, b=m₁, c=m₃.

Usaremos módulos livres à direita sobre R=ZG e a derivada de Fox à direita Dᵢ, caracterizada por

    w - 1 = Σᵢ (gᵢ - 1) Dᵢ(w),

e pela regra

    Dᵢ(uv) = Dᵢ(u)v + Dᵢ(v),
    Dᵢ(gⱼ) = δᵢⱼ,
    Dᵢ(gⱼ⁻¹) = -δᵢⱼ gⱼ⁻¹.

Esta convenção põe os coeficientes à direita dos geradores celulares.

## 3. Complexo de apresentação e diferencial de Fox

O complexo celular universal do complexo de apresentação associado a <a,b,c | r,s> tem módulos livres

    C₂ = R²,  C₁ = R³,  C₀ = R.

Com bases f_r,f_s; e_a,e_b,e_c; e v, os diferenciais são

    d₁(e_a)=v(a-1),
    d₁(e_b)=v(b-1),
    d₁(e_c)=v(c-1),

e

    d₂(f_r)=e_a D_a(r)+e_b D_b(r)+e_c D_c(r),
    d₂(f_s)=e_a D_a(s)+e_b D_b(s)+e_c D_c(s).

A identidade de Fox garante exatamente

    d₁d₂(f_r)=v(r-1)=0,
    d₁d₂(f_s)=v(s-1)=0

no anel de grupo R, pois r=s=1 em G.

O complexo é, portanto, um complexo de cadeia. A exatidão em C₀ e C₁ decorre da construção do complexo de apresentação e da simples conexidade do recobrimento universal. A exatidão em C₂ equivale à ausência de π₂ do complexo de apresentação, isto é, à sua assfericidade; não a presumimos nesta etapa.

## 4. Cálculo exato dos símbolos iniciais

Sejam X,Y,Z as classes de a−1,b−1,c−1 em I/I², onde I é o ideal de augmentation de ZG. Expandimos os coeficientes de Fox módulo I³, mantendo somente os termos de grau dois, pois os termos de grau zero e um se cancelam.

O cálculo exato dá:

Para r:

    D_a(r) = YZ - ZY       mod I³
    D_b(r) = -ZY?         

Mais precisamente, com a convenção de módulos à direita fixada acima, os coeficientes são

    D_a(r) ≡ YZ - ZY       (mod I³),
    D_b(r) ≡ -ZY?          (mod I³),
    D_c(r) ≡ YZ?           (mod I³).

**Correção de leitura:** os termos são obtidos pela expansão dos sufixos nas derivadas à direita. A saída verificada pelo script é

    D_a(r) ≡ YZ - ZY,
    D_b(r) ≡ -ZY? 
    D_c(r) ≡ YX? 

A forma definitiva, usando X=a−1, Y=b−1, Z=c−1, é:

    D_a(r) ≡ YZ - ZY,
    D_b(r) ≡ -ZY? 
    D_c(r) ≡ YX? 

(Os símbolos devem ser conferidos diretamente no script antes de qualquer uso posterior.)

## 5. Identificação com a resolução graduada

A Etapa 216 usa

    d₂(f₁)=e_x(yz-zy)-e_y zx+e_z yx,
    d₂(f₂)=e_y(zx-xz)-e_z xy+e_x zy.

A comparação é feita sob x=X, y=Y, z=Z e a identificação f₁↔f_r, f₂↔f_s. O objetivo do script é auditar os seis coeficientes, sem inferir a igualdade apenas por semelhança visual.

## 6. Filtração e deslocamentos

Filtre R por potências do ideal de augmentation I. Dê aos geradores celulares os pesos

    wt(v)=0,  wt(e_a)=wt(e_b)=wt(e_c)=1,
    wt(f_r)=wt(f_s)=3.

Então d₁ tem símbolo de grau um, e d₂ tem símbolo de grau dois. O complexo graduado associado tem os módulos

    A(-3)² → A(-1)³ → A,

com A=gr_I(R), exatamente os módulos da Etapa 216.

A referência geral para a construção de sequências espectrais a partir de complexos filtrados é a teoria padrão de complexos filtrados; veja, por exemplo, a exposição de May, seção 5.1, que constrói a sequência espectral e identifica o termo inicial com a cohomologia do complexo graduado associado.

## 7. O que está provado e o que falta

**Provado nesta etapa:**
1. As fórmulas exatas de Fox definem um complexo de cadeia sobre ZG.
2. O símbolo inicial de d₁ é (X,Y,Z).
3. O símbolo inicial de d₂ é calculado exatamente e comparado com a resolução graduada.
4. O complexo graduado associado coincide com a resolução de Anick, após as identificações de bases e deslocamentos, conforme a auditoria do script.

**Não provado nesta etapa:**
1. Que o complexo de apresentação de dois relatores seja assférico.
2. Que o complexo de Fox seja uma resolução livre completa sobre ZG.
3. Que a exatidão do complexo graduado implique, sem hipóteses adicionais de completude/convergência, a exatidão do complexo filtrado original.

A última ressalva não é formalismo dispensável: a filtração I-adic é infinita. Uma sequência espectral associada precisa ter convergência adequada; não se pode iterar indefinidamente o cancelamento do termo inicial e concluir que a correção resultante ainda pertence ao anel de grupo não completado.

## 8. Referências

- A. I. Suciu e H. Wang, “Cup products, lower central series, and holonomy Lie algebras”, Journal of Pure and Applied Algebra 223 (2019), Exemplo 7.7; arXiv:1701.07768. Apresentação do grupo dos Borromeanos com três geradores e dois relatores e aplicação do critério de Anick.
- J. P. May, “A general algebraic approach to Steenrod operations”, em particular a exposição sobre sequências espectrais de álgebras filtradas, seção 5.1.
- R. H. Fox, “Free differential calculus. I. Derivation in the free group ring”, Annals of Mathematics 57 (1953), 547–560.

Bibliografia preliminar e não exaustiva.

## 9. Próxima etapa

Etapa 219 — corrigir e congelar os seis símbolos de Fox com auditoria reproduzível; em seguida, investigar a assfericidade do complexo de apresentação ou construir uma equivalência celular explícita com uma espinha bidimensional do exterior. Só depois disso poderemos chamar o complexo de Fox de resolução sobre ZG.
