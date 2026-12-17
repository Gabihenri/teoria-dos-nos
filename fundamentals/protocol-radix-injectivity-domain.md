# Protocolo — condição de injetividade da codificação radix

## Objetivo
Formalizar exatamente quando a codificação inteira
\[
\rho_B(x,y)=x+By
\]
é injetiva e separar a validade no domínio observado de qualquer afirmação para coordenadas sem limite.

## Domínio e hipótese
Considere pares inteiros não negativos em
\[
D_B=\{(x,y)\in\mathbb Z_{\ge0}^2:0\le x<B\},\qquad B\in\mathbb Z_{>0}.
\]
A condição sobre a primeira coordenada é essencial. Não se pressupõe que a fórmula seja injetiva em todo \(\mathbb Z_{\ge0}^2\).

## Proposição a demonstrar
A aplicação \(\rho_B:D_B\to\mathbb Z_{\ge0}\) é injetiva. Sua inversa na imagem é
\[
x=n\bmod B,\qquad y=\lfloor n/B\rfloor.
\]
A prova deve usar unicidade do quociente e resto na divisão euclidiana.

## Necessidade do limite
Se a condição \(x<B\) for removida, há colisão:
\[
\rho_B(B,0)=B=\rho_B(0,1).
\]
Logo, o limite não é detalhe de implementação: integra a hipótese matemática do esquema.

## Aplicação ao censo AH.492
A auditoria anterior reporta \(\max x=9\), \(\max y=9\) e \(B=10\), portanto o domínio observado satisfaz a condição. A conclusão permanece condicionada à preservação desses limites no conjunto de dados e à inclusão da base no metadado do formato.

## Extensão
Para um conjunto finito com \(0\le x\le M_x\), escolher \(B=M_x+1\) garante injetividade. Se a base for variável por classe, ela deve ser armazenada por classe ou derivável sem ambiguidade. Uma base global pode ser usada tomando o maior limite entre todas as classes.

## Escopo
A proposição é matemática e geral sob as hipóteses declaradas. A aplicação numérica aos dados AH.492 é computacional e restrita ao censo auditado. Não implica economia universal de bytes, equivalência topológica, nem invariância de nós.
