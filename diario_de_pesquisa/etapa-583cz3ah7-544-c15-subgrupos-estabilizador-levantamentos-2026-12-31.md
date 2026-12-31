# AH.7.544-C15 — subgrupos do estabilizador e órbitas de levantamento

**Data:** 31/12/2026

## Objetivo

Classificar os resíduos admissíveis do estabilizador da seção, por modelo e por tupla de parâmetros do ansatz, e verificar sua estrutura de subgrupo. Em seguida, separar essa classificação da ação de mudanças de levantamento de AH.530.

## Estrutura do estabilizador

Seja B=(b_1,b_2) a base integral de ker_Z(I+H) determinada em AH.542. Cada vetor elegível é v=m b_1+n b_2. Como as condições são módulo 2, a projeção do estabilizador para a rede reduzida é um subconjunto de F_2^2.

A condição x phi(x)=1, restrita ao centro Z(N_c), é fechada sob produto: para x,y centrais,
[
(xy)\varphi(xy)=xy\varphi(x)\varphi(y)
=(x\varphi(x))(y\varphi(y)).
]
Logo, o conjunto de soluções é um subgrupo do centro. Sua imagem em F_2^2 é, portanto, um subgrupo aditivo. O verificador testa explicitamente esse fechamento para cada tupla admissível.

A coordenada central k de x=(v,k) não altera x phi(x), pois z é central, phi(z)=z e z^2=1. Assim, cada solução vetorial admissível vem acompanhada das duas escolhas k em F_2.

## Comparação com mudanças de levantamento

A ação de AH.530 modifica os geradores internos por t_i -> z^{r_i}t_i e altera os parâmetros (b,q). AH.544, por sua vez, determina o subgrupo de elementos x que estabilizam uma seção fixa. Mesmo que uma mudança de levantamento transporte um estabilizador para o estabilizador da apresentação transformada, isso não significa que fixe cada elemento nem que as órbitas coincidam. A comparação precisa ser feita como ação sobre pares (apresentação, seção), não como identificação informal de conjuntos.

## Verificação computacional

O verificador verificadores/ah7544_c15_stabilizer_subgroups.py:
- enumera todas as tuplas binárias que satisfazem a auditoria de relações AH.531;
- examina os quatro resíduos (m,n) módulo 2;
- impõe centralidade e a equação x phi(x)=1;
- agrupa os padrões de subgrupo e suas frequências;
- confirma o fechamento sob soma em F_2^2.

Os resultados numéricos são fornecidos pelo CI; não se antecipam contagens sem a execução concluída.

## Classificação

- **Demonstrado estruturalmente:** soluções formam subgrupo do centro; redução aos resíduos de F_2^2.
- **Em verificação computacional:** padrões e frequências por modelo e tupla.
- **Em aberto:** ação completa de mudanças de levantamento sobre pares apresentação/seção; extensões fora do ansatz; classificação cohomológica geral; classe de Whitehead em C15.

## Próximo passo

AH.545 deve formular a ação de AH.530 sobre os dados (c,b,q;phi,u) e derivar uma regra de transporte do estabilizador, distinguindo invariância ponto a ponto de conjugação/identificação entre apresentações.
