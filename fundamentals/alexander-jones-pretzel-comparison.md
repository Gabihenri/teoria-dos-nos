# Comparação de Alexander e Jones: o pretzel P(-3,5,7)

## 1. Resultado bibliográfico decisivo

Ryan A. Landvoy, “The Jones polynomial of pretzel knots and links”, *Topology and its Applications* 83 (1998), 135–147, DOI 10.1016/S0166-8641(97)00100-4, considera a família
[
P(c,-2c-1,-2c+1).
]
Na introdução (p. 136), registra que essa família tem polinômio de Alexander trivial. Na Proposição 5.1 (p. 145), prova que o polinômio de Jones é não trivial para todo inteiro ímpar (c<-1).

Para (c=-3), obtemos exatamente
[
P(-3,5,7).
]
Logo, este nó tem (Delta_K(t)=1), mas (V_K(t)
e1).

Referência: R. A. Landvoy, *The Jones polynomial of pretzel knots and links*, Topology Appl. 83 (1998), 135–147. DOI: https://doi.org/10.1016/S0166-8641(97)00100-4. PDF consultado: https://www.sciencedirect.com/science/article/pii/S0166864197001004/pdf.

## 2. Forma algébrica da demonstração de Landvoy

Na prova da Proposição 5.1, Landvoy reduz a hipótese de que o Jones normalizado seja o do nó trivial a uma igualdade entre polinômios de Laurent em (A). Para a família acima, a igualdade exigiria
[
egin{aligned}
&A^4+A^{-4c}(2A^8+2A^4+1+A^{-4})\
&+A^{-8c}(A^8-A^4)\
&-A^{-12c}(A^8+2A^4+2+A^{-4})\
&+A^{-16c}(A^4+1+A^{-4})\
&=A^8+2A^4+1.
end{aligned}
]
O autor observa que, para (c) ímpar negativo, essa igualdade só ocorre em (c=-1). Assim, para (c=-3), a diferença é não nula.

Substituindo (c=-3) e agrupando potências de (A), a diferença entre os dois lados é
[
egin{aligned}
D(A)={}&-1-A^4+A^{12}+2A^{16}+2A^{20}\
&-A^{28}-2A^{36}-2A^{40}+A^{48}+A^{52}.
end{aligned}
]
Como (D(A)
e0), o Jones normalizado não pode ser (1). A substituição (A=t^{-1/4}) preserva a não nulidade do polinômio de Laurent.

**Importante:** esta expressão é a diferença algébrica usada na prova de não trivialidade, não é apresentada como o polinômio de Jones completo do pretzel.

## 3. Comparação dos invariantes

| Objeto | Nó trivial (U) | (P(-3,5,7)) |
|---|---:|---:|
| Polinômio de Alexander normalizado | (1) | (1) |
| Polinômio de Jones normalizado | (1) | diferente de (1) |

Consequências:
1. Alexander não distingue este pretzel do unknot.
2. Jones distingue este pretzel do unknot.
3. Jones é estritamente mais discriminante que Alexander neste par específico.
4. Isso não demonstra que Jones seja um classificador completo, nem que Jones sempre determine Alexander por uma relação simples.

## 4. Verificador exato

O script associado reproduz a diferença (D(A)) com coeficientes inteiros e confirma:
- os expoentes e coeficientes após substituir (c=-3);
- que (D(A)) não é o polinômio nulo;
- que a normalização/substituição de variável não pode converter um polinômio não nulo em zero.

O verificador valida a álgebra da especialização da prova publicada. A afirmação topológica de que a expressão caracteriza a igualdade do Jones com o trivial é a Proposição 5.1 de Landvoy, não uma descoberta independente do script.

## 5. Limites e estatuto

**Demonstrado pela fonte:** para (c=-3), o Jones do pretzel não é trivial.

**Verificado exatamente no repositório:** a diferença de Laurent especializada é não nula.

**Não realizado nesta etapa:** cálculo completo e independente de todos os coeficientes de (V_{P(-3,5,7)}(t)) a partir do diagrama por expansão de estados de Kauffman.

**Conclusão:** o par ((Delta,V)) separa o pretzel do unknot, embora (Delta) isoladamente não o faça. Não há alegação de novidade.
