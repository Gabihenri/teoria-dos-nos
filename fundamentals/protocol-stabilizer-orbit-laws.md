# AH.7.507 — leis exatas dos tamanhos das órbitas dos estabilizadores

## Enunciado
Para a ação coordenada de um subgrupo (G\leq S_3) sobre triplas ((x,y,z)), o tamanho da órbita é dado pelo teorema órbita-estabilizador:
[
|G\cdot p|=|G|/|G_p|.
]

Nos quatro representantes canônicos usados em AH.506, os estabilizadores são:
- ((0,0,0,u)) e ((1,1,1,u)): (G=S_3), ordem 6;
- ((0,0,1,u)) e ((0,1,1,u)): (G\cong C_2), ordem 2.

## Classificação explícita
Para (S_3), a órbita de ((x,y,z)) tem:
- tamanho 1 se (x=y=z);
- tamanho 3 se exatamente duas coordenadas são iguais;
- tamanho 6 se as três são distintas.

Para (C_2), que troca as duas posições correspondentes aos bits iguais na assinatura, a órbita tem:
- tamanho 1 se as duas coordenadas nessas posições são iguais;
- tamanho 2 caso contrário.

## Verificação
O verificador enumera 64 triplas em ({0,1,2,3}^3) para cada um dos quatro representantes, totalizando 256 verificações exatas das fórmulas de tamanho de órbita.

## Limites
É uma aplicação elementar do teorema órbita-estabilizador à ação finita. Não constitui resultado sobre invariantes de nós ou links, e não implica por si só melhor compressão em bytes.
