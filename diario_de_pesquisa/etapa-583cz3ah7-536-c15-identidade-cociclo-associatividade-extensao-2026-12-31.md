# AH.7.536-C15 — identidade de cociclo por associatividade da extensão

**Data:** 31/12/2026  
**Escopo:** C15; continuação direta de AH.7.531–AH.7.535.

## Objetivo

Substituir a tentativa de provar a identidade de cociclo por enumeração de triplas por uma derivação estrutural, deixando explícitas as hipóteses que ainda precisam ser verificadas para cada representante.

## Lei de grupo e fator

Seja (N_c) o grupo de classe dois com elementos ((v,k)inmathbb Z^4	imesmathbb F_2) e lei
[
(v,k)(w,l)=(v+w,k+l+f_c(v,w)),
quad f_c(v,w)=sum_{i<j}v_jw_i c_{ij}pmod2.
]
Considere (z=(0,1)), central, e uma aplicação (arphi:N_c	o N_c) determinada por
[
arphi(t_j)=z^{b_j}t^{He_j},qquad arphi(z)=z.
]
O ansatz de extensão acrescenta um elemento (s) com
[
sns^{-1}=arphi(n),qquad s^2=z^qt^a.
]

Para a seção normal ( (v,epsilon)mapsto t^v s^epsilon), a multiplicação dos levantamentos produz
[
F((v,epsilon),(w,delta))
=
kappa_epsilon(w)+f_c(v,H^epsilon w)
+epsilondeltaigl(q+f_c(v+H w,a)igr),
]
onde (H^0w=w), (H^1w=Hw), e (kappa_0(w)=0), enquanto (kappa_1(w)) é a coordenada central da forma normal de (arphi(t^w)). Esta expressão deve ser lida com a convenção de forma normal usada em AH.531; não se deve substituir (kappa_1) por uma expressão linear sem considerar os termos cruzados de (f_c).

## Lema estrutural

Suponha que:

1. (Hin GL_4(mathbb Z));
2. (arphi) preserva a lei de (N_c) (incluindo os seis comutadores);
3. (arphi^2=operatorname{Inn}(t^a)) em (N_c);
4. (arphi(t^a)=t^a).

Então a apresentação
[
E=langle N_c,smid sns^{-1}=arphi(n), s^2=z^qt^aangle
]
é compatível com as relações de normalização, e a associatividade da multiplicação em (E) implica
[
F(g,h)+F(gh,k)=F(h,k)+F(g,hk)pmod2.
]

**Justificativa.** A condição 2 garante que a ação de conjugação por (s) respeita as relações internas de (N_c). A condição 3 garante que a conjugação dupla por (s) coincide com a conjugação por (s^2=z^qt^a). A condição 4 garante que (s) comuta com (s^2), como deve ocorrer em qualquer grupo. Com essas compatibilidades, a redução de palavras para a forma normal (n s^epsilon) é coerente. Comparar as duas reduções de ((hat ghat h)hat k) e (hat g(hat hhat k)) dá exatamente a identidade acima.

## Limite da conclusão

A argumentação é condicional à existência do grupo (E) com a forma normal declarada e à verificação integral das quatro condições. AH.531 verifica as relações em um modelo computacional de classe dois; AH.533 reduz o conjunto de parâmetros a um sistema afim. Isso não demonstra que o ansatz abrange todas as extensões centrais relevantes nem que órbitas de mudança de levantamento classificam (H^2).

A tentativa anterior de enumerar todos os triplos num domínio finito não é uma prova global. A execução CI associada a AH.535 também não é tratada como homologação nesta etapa.

## Classificação

- **Demonstrado condicionalmente:** se a extensão com as condições acima está bem definida e tem as formas normais indicadas, seu fator de seção é um 2-cociclo normalizado.
- **Verificado computacionalmente em etapas anteriores:** as relações de classe dois implementadas em AH.531/AH.533 para os parâmetros enumerados.
- **Em aberto:** prova independente e integral de que a apresentação fornece a extensão pretendida para cada representante; comparação por cobordos entre representantes; cobertura de todas as classes de (H^2); determinação da classe de Whitehead em C15.

## Próximo passo

AH.537 deve auditar a condição (H\in GL_4(\mathbb Z)), a ação (arphi) sobre a lei bilinear (f_c), e a extensão das verificações de geradores para todos os elementos por argumentos de homomorfismo, sem usar enumeração finita como substituto da prova.
