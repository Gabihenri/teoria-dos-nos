# Etapa 544 — coordenada livre das extensões Seifert — 15/12/2026

## Objetivo

Extrair uma coordenada inteira primitiva do fator livre de
\[
H^2(\Gamma_\Delta;\mathbb Z)
\cong \mathbb Z\oplus\mathbb Z_{\gcd(6,\Delta)}
\]
e avaliá-la na classe de extensão produzida pela cirurgia. O foco é entender a informação global que não aparece apenas nas restrições aos estabilizadores cônicos, em especial no caso euclidiano \(\Delta=6\).

A sequência de extensões e a convenção de parâmetros são as da etapa 540:
\[
e_{p/q}=[(0,1,-1,sq)],\qquad p-6q=s\Delta,\quad s\in\{\pm1\}.
\]

## 1. Um homomorfismo primitivo para \(\mathbb Z\)

Ponha
\[
L=\operatorname{lcm}(6,\Delta).
\]
Defina
\[
\lambda_\Delta(d,a,b,c)
=Ld-\frac L2a-\frac L3b-\frac L\Delta c.
\]
Todos os coeficientes são inteiros. Para as colunas
\[
r_1=(1,2,0,0),\quad r_2=(1,0,3,0),\quad
r_3=(1,0,0,\Delta)
\]
da matriz \(A_\Delta\), temos:
\[
\lambda_\Delta(r_1)=\lambda_\Delta(r_2)
=\lambda_\Delta(r_3)=0.
\]
Logo \(\lambda_\Delta\) desce ao cokernel e define
\[
\bar\lambda_\Delta:H^2(\Gamma_\Delta;\mathbb Z)\to\mathbb Z.
\]
Como
\[
\gcd\left(L,\frac L2,\frac L3,\frac L\Delta\right)=1,
\]
o homomorfismo é primitivo. Seu núcleo é precisamente a torção do cokernel, pois o posto do cokernel é um e a imagem é \(\mathbb Z\).

## 2. Avaliação na classe cirúrgica

Na classe \(e_{p/q}=[(0,1,-1,sq)]\):
\[
\begin{aligned}
\bar\lambda_\Delta(e_{p/q})
&=-\frac L2+\frac L3-\frac L\Delta sq\\
&=-\frac L6-\frac L\Delta sq\\
&=-\frac{L}{6\Delta}(\Delta+6sq).
\end{aligned}
\]
Da relação \(p-6q=s\Delta\), segue
\[
\Delta+6sq=s(p),
\]
e portanto
\[
\boxed{
\bar\lambda_\Delta(e_{p/q})
=-s\,\frac{L}{6\Delta}\,p.
}
\]
O fator \(L/(6\Delta)\) pode ser racional, mas o produto é inteiro para os pares primitivos que satisfazem a relação de cirurgia; a expressão original de \(\lambda_\Delta\) já o garante.

Sob a inversão da fibra ou a reflexão do quociente, a classe muda de sinal. Assim, o módulo
\[
\left|\bar\lambda_\Delta(e_{p/q})\right|
=\frac{L}{6\Delta}|p|
\]
é uma quantidade natural para a comparação de classes sob essas ações de sinal.

## 3. Caso euclidiano \(\Delta=6\)

Aqui \(L=6\), de modo que
\[
\lambda_6(d,a,b,c)=6d-3a-2b-c.
\]
Para a cirurgia:
\[
\boxed{\bar\lambda_6(e_{p/q})=-s\,p/6.}
\]
A primitividade de \((p,q)\) e a relação \(p-6q=\pm6\) implicam
\[
\gcd(p,q)=\gcd(6,q)=1,
\]
logo \(q\) é coprimo com 6 e \(p=6(q+s)\) é divisível por 6. Portanto a coordenada é inteira.

- Se \(p=0\), a coordenada livre é zero e estamos no caso excepcional euclidiano \(E^3\), com fibra infinita.
- Se \(p\ne0\), a coordenada livre é não nula; o grupo pertence ao regime Nil e o módulo da coordenada é \(|p|/6\).

Assim, no regime \(\Delta=6\), a componente livre recupera \(|p|/6\), compatível com a recuperação de \(|p|\) pela abelianização da etapa 526.

## 4. Regime hiperbólico \(\Delta\ge7\)

Para \(\Delta\ge7\), a mesma fórmula fornece uma coordenada livre inteira:
\[
\left|\bar\lambda_\Delta(e_{p/q})\right|
=\frac{\operatorname{lcm}(6,\Delta)}{6\Delta}|p|.
\]
Como \(\Delta\) é recuperável pelo quociente (etapa 543), essa coordenada também recupera \(|p|\). Ela não é um novo invariante independente da abelianização já calculada; é uma leitura cohomológica da componente livre da extensão.

A componente de torção continua sendo necessária para identificar a classe completa no cokernel. A etapa não afirma que a coordenada livre e o par \((\Delta,|p|)\) classifiquem, por si sós, os grupos totais.

## 5. O que ainda falta para a recíproca

Para provar que \((\Delta,|p|)\) é suficiente, ainda é preciso:
1. determinar a órbita da componente torsional da classe cirúrgica sob todos os automorfismos abstratos do quociente;
2. confirmar que as ações de sinal calculadas nas etapas 538 e 542 abrangem todos os automorfismos relevantes;
3. verificar que uma equivalência de classes centrais produz efetivamente um isomorfismo dos grupos totais com os parâmetros e convenções considerados;
4. tratar separadamente a base euclidiana \(\Delta=6\), sem transportar automaticamente argumentos hiperbólicos.

Portanto, o resultado desta etapa é um invariante necessário explícito, não uma classificação completa.

## 6. Verificação computacional

O script:
- verifica que \(\lambda_\Delta\) anula as três colunas de mudanças de levantamentos;
- verifica a primitividade dos coeficientes;
- testa a identidade da coordenada livre para pares \((p,q)\) primitivos em uma faixa finita, com \(6\le\Delta\le100\);
- confirma a fórmula especial \(-sp/6\) em \(\Delta=6\).

A prova geral é algébrica e está nas seções 1–3. Os testes são controles de implementação, não provas dos resultados topológicos.

## Conclusão

A componente livre da classe cirúrgica é explicitamente:
\[
\bar\lambda_\Delta(e_{p/q})
=-s\frac{\operatorname{lcm}(6,\Delta)}{6\Delta}p.
\]
Em particular, para \(\Delta=6\), ela é \(-sp/6\). Isso confirma cohomologicamente a escala de \(|p|\) e separa o caso euclidiano \(p=0\) do caso Nil \(p\ne0\).

A suficiência de \((\Delta,|p|)\) para isomorfismo dos grupos totais permanece como questão aberta nesta linha de investigação.

## Próxima etapa

Calcular explicitamente a componente de torção da classe cirúrgica no cokernel para \(\Delta\ge6\), expressar a classe por coordenadas de Smith e determinar sua órbita sob os automorfismos já realizados.

## Referências

- Hughes, S. “Cohomology of Fuchsian groups and non-Euclidean crystallographic groups.” *manuscripta mathematica* 170 (2023), 659–676.
- Scott, P. “The Geometries of 3-Manifolds.” *Bulletin of the London Mathematical Society* 15 (1983), 401–487.

## Homologação

CI aprovada nas execuções `49617514620` e `49617504681`; job `verify` concluído com `success` em ambas.
