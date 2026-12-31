# Etapa 583-CZ.3-AH.7.447-C15 — comparação das torções nas duas órbitas de multiplicadores

**Data:** 31/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`  
**Branch:** \`main\`

## 1. Questão e dados estabelecidos

Para autoaplicações de grau \(+1\) de \(L(15,1)\), a condição de admissibilidade é
\[
a^2\equiv1\pmod{15}.
\]
As soluções são \(a=1,4,11,14\), agrupadas em duas órbitas pela relação de sinal:
\[
\{1,14\},\qquad\{4,11\}.
\]

Não se recalculam os mapas celulares nem a unidade residual do representante \(a=4\). Usamos:
- a construção celular e a unidade residual \(F=F_3^{(4)}\), AH.7.405–406 e AH.7.436–437;
- a base integral de \(\operatorname{Wh}(C_{15})\) e as coordenadas de \([F]\), AH.7.446-C15;
- a conjugação complexa e a classificação homotópica por multiplicador e grau, AH.7.417–418.

## 2. Multiplicador \(a=1\)

O mapa identidade
\[
\operatorname{id}:L(15,1)\longrightarrow L(15,1)
\]
tem multiplicador \(a=1\), grau \(+1\) e torção zero, pois é uma equivalência simples:
\[
\boxed{\tau_1=0.}
\]
Pela injetividade da classificação por multiplicador e grau (AH.7.418), qualquer mapa de grau \(+1\) com multiplicador \(1\) é homotópico à identidade. A conclusão independe da escolha do representante celular.

## 3. Multiplicador \(a=4\)

Para o mapa celular construído com multiplicador \(a=4\), a convenção de Davis–Kirk adotada no estudo identifica a torção com
\[
\tau_4=[F]^{-1},\qquad F=F_3^{(4)}.
\]
A AH.7.446-C15 construiu a base integral
\[
([V_1],[V_2],[V_3],[V_4])
\]
de \(\operatorname{Wh}(C_{15})\cong\mathbb Z^4\) e obteve
\[
[F]=(0,2,0,-3).
\]
Logo
\[
\boxed{\tau_4=(0,-2,0,3).}
\]
Em particular, \(\tau_4\neq0\) e tem ordem infinita. Pela classificação por multiplicador e grau, todo mapa de grau \(+1\) com multiplicador \(4\) é homotópico ao representante construído; sua torção é, portanto, a mesma.

## 4. Multiplicadores opostos

A conjugação complexa simultânea
\[
c(z_1,z_2)=(\overline z_1,\overline z_2)
\]
induz um homeomorfismo de grau \(+1\) em \(L(15,1)\) e inverte o gerador do grupo fundamental. Assim, se \(f_4\) é o representante de multiplicador \(4\), então \(f_4\circ c\) tem multiplicador \(-4\equiv11\pmod{15}\) e o mesmo grau.

A classificação homotópica AH.7.418 implica que qualquer mapa de grau \(+1\) com multiplicador \(11\) é homotópico a \(f_4\circ c\). Como \(c\) é um homeomorfismo e, portanto, uma equivalência simples, \(\tau(c)=0\); pela fórmula de composição da torção,
\[
\tau(f_4\circ c)=\tau(f_4).
\]
Consequentemente,
\[
\boxed{\tau_{11}=\tau_4=(0,-2,0,3).}
\]

Do mesmo modo, \(c\) tem multiplicador \(-1\equiv14\pmod{15}\), grau \(+1\) e torção zero. Pela classificação homotópica, qualquer mapa de grau \(+1\) com multiplicador \(14\) é homotópico a \(c\). Portanto
\[
\boxed{\tau_{14}=\tau_1=0.}
\]

## 5. Comparação final

As quatro torções, na base integral da AH.7.446-C15, são:

| Multiplicador \(a\) | Órbita de sinal | Coordenadas de \(\tau_a\) |
|---:|:---:|:---:|
| 1 | \(\{1,14\}\) | \((0,0,0,0)\) |
| 14 | \(\{1,14\}\) | \((0,0,0,0)\) |
| 4 | \(\{4,11\}\) | \((0,-2,0,3)\) |
| 11 | \(\{4,11\}\) | \((0,-2,0,3)\) |

As duas órbitas têm torções distintas:
\[
\boxed{\tau_1\neq\tau_4.}
\]
A diferença é a classe infinita \([F]^{-1}\). Portanto, para as autoaplicações de grau \(+1\) de \(L(15,1)\), a torção distingue as duas órbitas de multiplicadores admissíveis, embora seja constante dentro de cada órbita de sinal.

## 6. Alcance e ressalvas

**Concluído nesta etapa:**
1. torção zero para a órbita \(\{1,14\}\);
2. torção \((0,-2,0,3)\) para a órbita \(\{4,11\}\);
3. distinção das duas órbitas por uma classe de ordem infinita;
4. independência da escolha de representantes celulares, sob a classificação homotópica por multiplicador e grau.

**Não afirmado:** esta comparação não estabelece uma fórmula geral para grupos cíclicos compostos arbitrários, nem para outros alvos \(L(15,q')\). O resultado refere-se às autoaplicações de grau \(+1\) de \(L(15,1)\), com as convenções e identificações explicitadas.

A etapa usa resultados matemáticos anteriores e não declara uma nova execução de CI. A verificação remota de workflows deve ser relatada separadamente.

Não se faz alegação de originalidade ou prioridade.
