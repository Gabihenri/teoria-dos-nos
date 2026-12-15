# Etapa 539 — cohomologia do grupo triangular — 15/12/2026

## Objetivo

Calcular
\[
H^2(\Gamma;\mathbb Z),\qquad
\Gamma=\langle x,y,z\mid x^2=y^3=z^\Delta=xyz=1\rangle,
\quad \Delta\ge7,
\]
e separar a cohomologia do grupo completo da cohomologia do subgrupo cônico \(C_\Delta=\langle z\rangle\).

## Resultado publicado utilizado

Sam Hughes, “Cohomology of Fuchsian groups and non-Euclidean crystallographic groups”, *manuscripta mathematica* 170 (2023), 659–676, DOI 10.1007/s00229-022-01369-z.

O artigo calcula os grupos de (co)homologia de Fuchsianos cocompactos. Para assinatura orientável \([g;m_1,\ldots,m_r]\), a fórmula de cohomologia em grau 2 é
\[
H^2(\Gamma;\mathbb Z)\cong
\mathbb Z\oplus\bigoplus_{j=1}^{r-1}\mathbb Z_{t_j}.
\]
Os \(t_j\) são fatores invariantes obtidos a partir dos máximos divisores comuns dos produtos \(j\)-a-j dos períodos cônicos (Hughes, Definição 1.1 e Teorema 1.4(a)). A apresentação e a convenção para os fatores invariantes também são compatíveis com o cálculo homológico do Teorema 1.2(a).

Para a assinatura \([0;2,3,\Delta]\), há dois fatores:
\[
\widehat t_1=\gcd(2,3,\Delta)=1,
\]
\[
\widehat t_2=\gcd(2\cdot3,2\Delta,3\Delta)
=\gcd(6,\Delta).
\]
Como \(t_1=\widehat t_1\) e \(t_2=\widehat t_2/\widehat t_1\), obtemos
\[
t_1=1,\qquad t_2=\gcd(6,\Delta).
\]
Logo,
\[
\boxed{H^2(\Gamma;\mathbb Z)
\cong\mathbb Z\oplus\mathbb Z_{\gcd(6,\Delta)}}.
\]
O fator \(\mathbb Z_1\) é trivial.

## Exemplos

\[
\begin{array}{c|c|c}
\Delta&\gcd(6,\Delta)&H^2(\Gamma;\mathbb Z)\\ \hline
7&1&\mathbb Z\\
8&2&\mathbb Z\oplus\mathbb Z_2\\
9&3&\mathbb Z\oplus\mathbb Z_3\\
10&2&\mathbb Z\oplus\mathbb Z_2\\
11&1&\mathbb Z\\
12&6&\mathbb Z\oplus\mathbb Z_6\\
15&3&\mathbb Z\oplus\mathbb Z_3
\end{array}
\]

## Distinção essencial: grupo completo versus subgrupo cônico

Para o subgrupo cônico cíclico isolado,
\[
H^2(C_\Delta;\mathbb Z)\cong\mathbb Z/\Delta\mathbb Z.
\]
Isso não é o mesmo que \(H^2(\Gamma;\mathbb Z)\). A restrição
\[
\operatorname{res}_{C_\Delta}^{\Gamma}:
H^2(\Gamma;\mathbb Z)\longrightarrow
H^2(C_\Delta;\mathbb Z)
\]
pode enviar a parte livre e a parte de torção para classes cíclicas; sua imagem e sua normalização precisam ser calculadas. Portanto, não se pode inferir que o resíduo \(sq\bmod\Delta\) seja, por si só, a classe global da extensão central.

A conclusão das etapas 535–538 sobre a ação dos automorfismos na classe do gerador periférico continua sendo uma informação sobre a restrição local. Ela não substitui o cálculo global de \(H^2\).

## Consequência para a extensão de cirurgia

Extensões centrais de \(\Gamma\) por \(\mathbb Z\), com ação trivial no núcleo, são classificadas por \(H^2(\Gamma;\mathbb Z)\), uma vez fixadas as identificações do quociente e do núcleo. A apresentação da cirurgia deve ser convertida em um cociclo/classe nessa decomposição:
\[
H^2(\Gamma;\mathbb Z)
\cong\mathbb Z\oplus\mathbb Z_{\gcd(6,\Delta)}.
\]
A classificação de extensões abstratas dos grupos totais ainda exige considerar automorfismos do quociente e a possível inversão do gerador central. Não concluímos nesta etapa que resíduos diferentes implicam grupos não isomorfos.

## Verificação computacional

O script calcula os máximos divisores comuns dos produtos de períodos, forma os fatores invariantes \(t_1,t_2\), e confirma a fórmula para \(\Delta=7,\ldots,500\). Os exemplos explícitos também são verificados.

O script não prova o teorema de Hughes, não calcula o cociclo da cirurgia e não calcula a aplicação de restrição à classe cônica. Esses pontos são tratados como resultados teóricos externos ou problemas ainda abertos.

## Conclusão

Para \(\Gamma(2,3,\Delta)\), \(\Delta\ge7\),
\[
\boxed{H^2(\Gamma;\mathbb Z)=
\mathbb Z\oplus\mathbb Z_{\gcd(6,\Delta)}}.
\]
A torção global é controlada por \(\gcd(6,\Delta)\), e não por \(\Delta\). A classe local em \(H^2(C_\Delta;\mathbb Z)\cong\mathbb Z/\Delta\) só pode ser relacionada à classe global após calcular a restrição.

## Próxima etapa

Calcular explicitamente a restrição
\[
H^2(\Gamma;\mathbb Z)\to H^2(C_\Delta;\mathbb Z)
\]
e expressar a extensão central de cirurgia na decomposição global. Em seguida, determinar a ação dos automorfismos \(u=\pm1\) e \(h\mapsto h^{\pm1}\) nessa classe.

## Referência

Hughes, Sam. “Cohomology of Fuchsian groups and non-Euclidean crystallographic groups.” *manuscripta mathematica* 170 (2023), 659–676. DOI: 10.1007/s00229-022-01369-z.

## Homologação

CI aprovada na execução `49615540910`; job `verify` concluído com `success`. A execução inicial identificou um valor esperado incorreto no caso de teste Δ=18; a tabela foi corrigida para \(\gcd(6,18)=6\) e a execução posterior passou.
