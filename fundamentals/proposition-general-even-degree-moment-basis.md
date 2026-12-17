# Proposição — dimensão da base de momentos mistos sob reversão em grau par

## Hipóteses

Considere as oito classes de incidência da auditoria AH.478, com a involução
[
(a,b,c,u)longmapsto(b,a,c,u).
]
Há quatro classes fixas e dois pares de classes permutadas.

Para um grau total par (n=2k), defina
[
S_s(p,q)=sum_{xin s}X(x)^pY(x)^q,qquad p+q=n.
]
Suponha a identidade de reversão
[
S_{s^*}(p,q)=S_s(q,p).
]
Nas classes fixas, (s=s^*), logo (S_s(p,q)=S_s(q,p)).

## Enunciado

Sob essas hipóteses, o número de posições independentes necessárias para representar os momentos mistos de grau total (n), nas oito classes, é
[
oxed{N_{mathrm{ind}}(n)=4left(rac n2+1ight)+2(n+1)=4n+6.}
]
O número bruto de posições é (8(n+1)). Portanto, o número de posições reconstruíveis por reversão é
[
oxed{N_{mathrm{red}}(n)=8(n+1)-(4n+6)=4n+2.}
]

## Demonstração

Em uma classe fixa, os (n+1=2k+1) pares ordenados ((p,q)), com (p+q=n), são identificados pela involução ((p,q)leftrightarrow(q,p)). Como (n=2k), há (k+1) órbitas: (k) pares fora da diagonal e um ponto fixo (p=q=k). Cada uma das quatro classes fixas requer, assim, (k+1) representantes.

Em cada par de classes distintas (s,s^*), todos os (n+1) momentos de uma classe determinam os (n+1) momentos da outra por transposição. Há dois pares, contribuindo (2(n+1)) representantes.

Somando:
[
4(k+1)+2(2k+1)=8k+6=4n+6.
]
Subtraindo do total bruto (8(n+1)), obtém-se (4n+2) posições reconstruíveis. (square)

## Soma para os graus 2, 4, ..., 2r

Se a auditoria for feita simultaneamente nos graus pares (2,4,ldots,2r), então
[
oxed{N_{mathrm{ind}}^{(le 2r)}=4r^2+10r,}
]
[
oxed{N_{mathrm{bruto}}^{(le 2r)}=8r(r+2),}
]
e
[
oxed{N_{mathrm{red}}^{(le 2r)}=4r^2+6r.}
]

Para (r=4), recuperam-se 104 representantes independentes, 192 posições brutas e 88 posições reconstruíveis, em acordo com AH.486.

## Limite lógico e escopo

A fórmula é combinatória e condicional à identidade de transposição. AH.485 verificou essa identidade computacionalmente para os graus 2, 4, 6 e 8 da instância. A extensão para graus superiores requer que a identidade de reversão seja estabelecida para esses momentos; a contagem de órbitas, por si só, não prova essa extensão.

O resultado trata exclusivamente da representação dos momentos mistos das trocas de árvores geradoras no grafo auxiliar. Não é invariante de nó ou enlace nem afirmação probabilística.
