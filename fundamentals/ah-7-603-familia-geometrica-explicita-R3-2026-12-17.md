# AH.7.603 — família geométrica explícita para Reidemeister III

**Data:** 17/12/2026  
**Escopo:** construção analítica de três arcos orientados, com seis extremos fixos, cujo diagrama projetado atravessa um evento triplo genérico.  
**Status:** construção matemática explícita e verificações computacionais auxiliares publicadas. Execução local/CI não confirmada. Não é transcrição da figura G2.

## 1. Construção no espaço

Considere (x\in[-1,1]), parâmetro (-1/4<\lambda<1/4), e três arcos em \(\mathbb R^3\):

\[
\begin{aligned}
A(x)&=(x,0,2),\\
B(x)&=(x,x,1),\\
C_\lambda(x)&=(x,2x-\lambda(1-x^2),0).
\end{aligned}
\]

A projeção considerada é \(\pi(x,y,z)=(x,y)\). As orientações são todas no sentido crescente de \(x\).

Os três arcos permanecem disjuntos no espaço porque têm coordenadas \(z\) constantes e distintas: \(z_A=2>z_B=1>z_C=0\). Logo, a família não cria colisão física entre strands.

O domínio projetado pode ser tomado como o retângulo \(D=[-1,1]\times[-3,3]\), que é um disco topológico. Cada arco encontra a fronteira apenas nos extremos \(x=\pm1\).

## 2. Fronteira fixa

Como \(1-x^2=0\) em \(x=\pm1\), os seis extremos projetados são independentes de \(\lambda\):

| Strand | Extremo esquerdo | Extremo direito |
|---|---|---|
| A | (-1, 0) | (1, 0) |
| B | (-1, -1) | (1, 1) |
| C | (-1, -2) | (1, 2) |

Os extremos espaciais também são fixos, pois as coordenadas \(z\) não variam. Portanto, a deformação mantém os seis pontos da fronteira individualmente fixos.

## 3. Cruzamentos e ordem

As equações dos cruzamentos projetados são:

- AB: \(x=0\);
- AC: \(2x=\lambda(1-x^2)\);
- BC: \(x=\lambda(1-x^2)\).

As raízes relevantes são:

\[
x_{AB}=0,\qquad
x_{AC}=\frac{\lambda}{1+\sqrt{1+\lambda^2}},\qquad
x_{BC}=\frac{2\lambda}{1+\sqrt{1+4\lambda^2}}.
\]

Para \(|\lambda|<1/4\), as funções que definem AC e BC são estritamente crescentes em \([-1,1]\): suas derivadas são, respectivamente, \(2+2\lambda x>0\) e \(1+2\lambda x>0\). Como os valores nos extremos têm sinais opostos, cada equação tem exatamente uma raiz no intervalo. As inclinações das três strands são distintas: \(0\), \(1\) e \(2+2\lambda x\), com a última maior que \(3/2\). Assim, os cruzamentos são transversais.

Para \(\lambda>0\):
\[
x_{AB}<x_{AC}<x_{BC}.
\]

Para \(\lambda<0\):
\[
x_{BC}<x_{AC}<x_{AB}.
\]

Em \(\lambda=0\), os três cruzamentos projetados coincidem em \((0,0)\). Como as alturas continuam distintas, trata-se de um evento triplo apenas na projeção, não de um ponto triplo espacial.

Portanto, ao atravessar \(\lambda=0\), a ordem dos três cruzamentos se inverte sem cruzamentos adicionais. Essa é a estrutura geométrica do movimento R3.

## 4. Relações over/under e sinais

A ordem de altura é constante:
\[
A>B>C.
\]
Logo, em todo o intervalo:
- em AB, A passa sobre B;
- em AC, A passa sobre C;
- em BC, B passa sobre C.

A relação over/under é uma ordem total coerente, não cíclica. Com as três orientações no sentido crescente de \(x\), os determinantes \(\det(t_{over},t_{under})\) são positivos nos três cruzamentos. Assim, sob a convenção de sinal definida por esse determinante, os três sinais são +1. Uma fonte que adote a convenção oposta atribuirá os três sinais -1; o ponto invariável é a coerência e a constância dos sinais ao longo da família.

## 5. Derivação das rotações combinatórias AH.7.601

A rotação local não precisa ser escolhida para forçar uma face comum: ela é induzida pelas direções tangentes dos arcos no diagrama. Com os nomes de darts usados na fixture anterior, a ordem cíclica pode ser representada por:

- \(v_{AB}\): (aAB, bAB, aABp, bABp);
- \(v_{AC}\): (aAC, cACp, aACp, cAC);
- \(v_{BC}\): (bBC, cBC, bBCp, cBCp).

A rotação em \(v_{AC}\), que difere da forma usada nos outros dois crossings, decorre do fato geométrico de que, nesse vértice, uma das ligações internas aponta para a direita e a outra para a esquerda. Ela não é uma inversão arbitrária.

A associação dos portos é:

| Estado | Porto esquerdo A | Porto esquerdo B | Porto esquerdo C | Portos direitos |
|---|---|---|---|---|
| \(\lambda>0\) | AB | AB | AC | A→AC, B→BC, C→BC |
| \(\lambda<0\) | AC | BC | BC | A→AB, B→AB, C→AC |

Isso corresponde precisamente à troca de incidências crossing–porto da fixture AH.7.601. A fixture existente nomeia o estado \(\lambda>0\) como `before` e o estado \(\lambda<0\) como `after`; a escolha do sentido do parâmetro é convencional.

## 6. Verificações de software

Foram adicionados:
- `scripts/verify_r3_geometric_model.py`: calcula as posições dos cruzamentos e verifica a ordem para parâmetros nos dois lados de zero, a degenerescência projetada em zero e o intervalo admitido;
- `tests/test_verify_r3_geometric_model.py`: casos positivos e negativos, evento triplo projetado, extremos fixos e rejeição de parâmetro fora do intervalo.

Esses arquivos são verificadores auxiliares do modelo analítico. Não se declara que os testes foram executados nem que CI foi aprovada.

## 7. Conclusão e limites

**Resultado demonstrado analiticamente:** a família explícita de três arcos espaciais disjuntos, com seis extremos fixos, produz diagramas projetados com três cruzamentos transversais cuja ordem se inverte através de um único evento triplo projetado. A ordem over/under é coerente e permanece fixa. As rotações e as trocas de incidência da fixture AH.7.601 são compatíveis com essa realização geométrica.

**Ainda não demonstrado:** que os discos verdes ou os movimentos específicos desenhados nas páginas 45–46 de Carmi–Cohen sejam exatamente os discos e as transcrições desta construção. A realização genérica de R3 não homologa automaticamente os movimentos de G2.

## 8. Próxima etapa — AH.7.604

Comparar, sem preencher dados ilegíveis por inferência, o certificado geométrico AH.7.603 com cada movimento R3 extremo de G2: identificar os seis portos, a ordem ao longo das strands, as relações over/under, os sinais e a correspondência dos portos antes/depois. Os campos não observáveis devem continuar como `unknown`. A homologação exige evidência visual independente da figura original e demonstração de que os discos locais contêm somente as três strands relevantes.
