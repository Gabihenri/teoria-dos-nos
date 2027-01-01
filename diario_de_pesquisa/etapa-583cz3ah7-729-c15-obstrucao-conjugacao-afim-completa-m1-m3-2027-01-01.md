# AH.7.729-C15 — obstrução à conjugação afim completa M1–M3

**Data:** 2027-01-01  
**Frente:** Teoria dos Nós — C15  
**Estado:** demonstração algébrica exata registrada; CI a confirmar.

## Questão

Para os modelos afins M1 e M3, existe conjugação no toro por uma aplicação
\(F(x)=Px+\beta\), com \(P\in GL(4,\mathbb Z)\)?

A condição necessária na parte linear é \(PH_1=H_3P\). A translação
\(\beta\) não pode corrigir a ausência de uma parte linear unimodular.

## Resolução inteira

Escrevendo as entradas livres e resolvendo as 16 equações lineares, a
família completa dos intertwiners inteiros pode ser parametrizada por
\(a,b,c,d,r,s,g,h\in\mathbb Z\). Defina
\[
e=2c-2a-3r,\qquad f=6d-2b-3s.
\]
Então
\[
P=\begin{pmatrix}
r&s&0&0\\
g-e&3h-f&g&h\\
a&b&c&d\\
e&f&0&0
\end{pmatrix}.
\]
A substituição direta dá \(PH_1=H_3P\), e a eliminação linear fornece
todas as soluções inteiras dessa forma. O determinante fatoriza exatamente:
\[
\det P=2(ch-dg)(-as+br+cs-3dr).
\]
Logo todo intertwiner inteiro tem determinante par. Nenhum pertence a
\(GL(4,\mathbb Z)\).

## Conclusão

Não existe conjugação afim entre as ações de toro M1 e M3, mesmo permitindo
translação \(\beta\), pois a parte linear necessária não pode ser
unimodular.

## Limites

O resultado compara somente os modelos codificados M1 e M3. Não demonstra
que a colagem original C15 seja qualquer desses quocientes, não classifica
isomorfismos abstratos dos grupos e não calcula \(Wh(C_{15})\). A CI
dedicada deve ser consultada separadamente; teste local ou identidade
algébrica não equivalem a homologação de CI.
