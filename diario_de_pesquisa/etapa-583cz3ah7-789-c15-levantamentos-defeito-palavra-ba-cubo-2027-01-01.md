# AH.7.789-C15 — levantamentos de a,b e defeito de (ba)^3

**Data:** 2027-01-01  
**Estado:** verificador finito homologado por CI (run 53133756424; job verify, etapa Verify lift defect in finite model); levantamento integral completo ainda não construído.

## Auditoria de homologações anteriores

- AH.7.734: a execução antiga 53123518903 falhou. Após reforço do teste da lei de escala dos fatores de Smith, a execução 53132800493 concluiu com sucesso; job verify, etapa Verify quotient lattice layers. Esta é a execução válida para homologação.
- AH.7.760: não há workflow nem CI própria. A etapa é uma redução estrutural/formulação, não uma homologação computacional independente.

## Construção finita dos levantamentos

Identificamos S4 com AGL(2,F2), agindo nos quatro pontos
0=(0,0), 1=(1,0), 2=(0,1), 3=(1,1). Assim, a=(2 3) e
b=(1 2) são enviados a pares de isometrias (A_a,B_a) e
(A_b,B_b). Para cada modelo e k, o algoritmo usa os dados
integrais de quadrado e comutador (AH.750–AH.758), reduzidos ao
modelo finito de classe dois. Enumera mapas centrais C compatíveis
com cada par (A,B), e constrói levantamentos
g~(u,z)=(Au,Cz+h(u)) pela cochain h do critério AH.758.

Calcula então w=(b~ a~)^3 em todos os 128 elementos do grupo
finito. A palavra atua trivialmente em V; seu defeito remanescente
está no centro Z. São enumeradas também as escolhas de C para a e b, bem como os 64 twists de H=Hom(V,T) em cada levantamento. Nos quatro casos representativos (M1,k=1; M1,k=2; M2,k=2; M3,k=2), nenhuma das 64 combinações de mapas centrais compatíveis no resíduo módulo 2 de C0 torna simultaneamente a²=b²=1; em 0/64 o relator também é identidade. Para um par canônico de mapas C, 64×64 twists de H dão 64/4096 pares com a²=b²=1 e 32/4096 pares que satisfazem simultaneamente a²=b²=1 e (ba)³=1. Os números são iguais nos quatro casos.

**Limite crucial:** este cálculo é no quociente finito de classe
dois, construído a partir dos dados integrais; não é ainda um
levantamento no grupo integral N_v nem um cálculo completo do
elemento em C0. Não se declara cisão ou não cisão da extensão
integral.

## Fórmula exata de mudança de levantamentos

Se levantamentos integrais a~ e b~ existirem e forem modificados
por u_a,u_b em C0, ponha
x=b~ a~, c=u_b alpha_b(u_a), e
alpha_g(u)=g~ u g~^{-1}. Então b~' a~'=cx e, sem supor que
C0 seja abeliano,

    (b~' a~')^3 = c alpha_x(c) alpha_x^2(c) x^3.

Logo a classe do defeito varia por uma norma não abeliana de
comprimento três, além da ação de conjugação. O cálculo integral
exige determinar a ação de x sobre C0 e a imagem de x^3 em C0.

## Situação

O verificador calcula o defeito para levantamentos no modelo finito de classe dois e enumera as escolhas centrais disponíveis. A CI confirma os números acima. O resultado mostra que o defeito pode ser anulado por certos twists de H no modelo finito, mas isso ainda não constrói seções dos dois fatores D8: é necessário levantar todos os geradores e verificar todas as relações internas e de amalgamação. A fórmula de mudança de levantamento é uma identidade de grupos válida no caso integral. A existência e a avaliação de levantamentos
integrais específicos permanecem pendentes.

