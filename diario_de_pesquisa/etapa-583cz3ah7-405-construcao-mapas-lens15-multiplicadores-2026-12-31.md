# Etapa 583-CZ.3-AH.7.405 — construção dos mapas celulares candidatos para L(15,1) → L(15,1)

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Escopo

Inicia-se o primeiro caso composto da família de mapas lens considerada. Para autoaplicações de (L(15,1)), a condição de grau (+1) é
[
a^2\equiv1\pmod{15},
]
cujas soluções são (a=1,4,11,14). Elas se agrupam em pares opostos ({1,14}) e ({4,11}).

Esta etapa constrói os representantes (a=1) e (a=4), sem assumir que a igualdade das torções para multiplicadores opostos já esteja estabelecida neste caso. A classificação completa e a comparação das classes de Whitehead ficam para etapas posteriores.

## 2. Convenções Davis–Kirk

Usamos (p=15), (q=q'=1), (r=r'=1), e
[
R=\mathbb Z[t]/(t^{15}-1),\qquad N=1+t+\cdots+t^{14}.
]
Na identificação comum dos anéis de grupo usada nas equações (11.8)–(11.10) de Davis–Kirk, o domínio tem diferenciais (t^a-1,N,t^a-1), e o contradomínio tem (t-1,N,t-1).

Escolhemos (F_2=F_1). As fórmulas dão
[
F_1=1+t+\cdots+t^{a-1},\qquad
F_3=F_1^2+\beta N.
]
A condição de grau (+1) exige augmentation (arepsilon(F_3)=1), portanto
[
a^2+15\beta=1,qquad \beta=(1-a^2)/15.
]
Para (a=1) e (a=4), (eta) é inteiro.

## 3. Representante (a=1)

Temos
[
F_1^{(1)}=F_2^{(1)}=1,\qquad F_3^{(1)}=1.
]
As identidades de cadeia são imediatas:
[
(t-1)F_1^{(1)}=t-1,
\qquad
(t-1)F_3^{(1)}=(t-1)F_2^{(1)}.
]
O pivô residual é a unidade (1\in R), com inverso (1). A classe residual de (K_1(R)), e portanto sua imagem em (\operatorname{Wh}(C_{15})), é trivial.

## 4. Representante (a=4)

Agora
[
F_1^{(4)}=F_2^{(4)}=1+t+t^2+t^3,
\qquad \beta=-1,
]
e
[
F_3^{(4)}=(1+t+t^2+t^3)^2-N.
]
Reduzindo módulo (t^{15}-1):
[
\begin{aligned}
F_3^{(4)}={}&t+2t^2+3t^3+2t^4+t^5\
&-t^7-t^8-t^9-t^{10}-t^{11}-t^{12}-t^{13}-t^{14}.
\end{aligned}
]
A augmentation é (16-15=1). As equações de cadeia seguem das identidades
[
(t-1)(1+t+t^2+t^3)=t^4-1,
]
[
(t-1)F_3^{(4)}=(t^4-1)F_2^{(4)}.
]

Além disso, (F_3^{(4)}) é unidade no anel integral (R). Um inverso explícito é
[
\begin{aligned}
(F_3^{(4)})^{-1}={}&2t-t^2-t^3+t^4+t^5-t^6-t^7\
&+2t^8-t^{10}-t^{11}+3t^{12}-t^{13}-t^{14}.
\end{aligned}
]
A identidade (F_3^{(4)}(F_3^{(4)})^{-1}=1) é verificada por redução dos expoentes módulo 15.

## 5. O que está estabelecido e o que falta

**Estabelecido algebricamente nesta etapa:**
- a lista dos quatro multiplicadores admissíveis;
- os mapas de cadeia candidatos para (a=1) e (a=4), nas convenções indicadas;
- augmentation (+1) dos componentes superiores;
- unidade integral dos dois pivôs residuais, com inversos explícitos.

**Ainda não estabelecido:**
- a extração completa da torção dos cones, com todas as bases e sinais fixados;
- as coordenadas das classes em uma base integral de (\operatorname{Wh}(C_{15}));
- a comparação entre (a=1) e (a=4), e entre os representantes opostos;
- a identificação rigorosa de cada mapa de cadeia com uma equivalência geométrica específica, além das hipóteses do teorema de existência.

A unidade de (F_3) não implica que sua classe em (\operatorname{Wh}(C_{15})) seja automaticamente trivial. Por isso, não se declara nesta etapa que a torção de (a=4) é nula.

## 6. Verificação computacional

Foi criado `simulacoes/torcao_whitehead_lens_15.py`, que verifica em aritmética polinomial inteira:
- as quatro raízes de (a^2=1\pmod{15});
- as identidades de cadeia para (a=1,4);
- as augmentações;
- os inversos integrais dos dois (F_3).

O cálculo algébrico do inverso para (a=4) foi obtido por resolução exata do sistema circulante de coeficientes. A execução do novo script e qualquer CI remota não são declaradas nesta etapa.

## Referência

James F. Davis e Paul Kirk, *Lecture Notes in Algebraic Topology*, seção 11.6, “Torsion and lens spaces”, Teorema 11.35 e equações (11.8)–(11.10): https://webhomes.maths.ed.ac.uk/~v1ranick/papers/davkir.pdf
