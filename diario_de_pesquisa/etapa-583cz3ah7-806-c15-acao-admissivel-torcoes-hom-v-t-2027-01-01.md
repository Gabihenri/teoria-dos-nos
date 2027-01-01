# AH.7.806-C15 — teste da ação admissível sobre Hom(V,T)

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada; run 53142626535, job verify, etapa Verify admissible twist action.

## Resultado

O espaço de twists é H=Hom(V,T)≅F₂⁶, identificado com
matrizes 2×3. A ação estrutural dos pares (A,B)∈Isom(β)
é φ↦BφA⁻¹. A imagem contém exatamente 24 transformações.

Os mapas específicos F,G construídos em AH.805 não pertencem
a essa imagem:
- F não é induzido por nenhum dos 24 pares (A,B);
- G também não é induzido por nenhum dos 24 pares.

Foi feito o teste mais forte: permitir ações admissíveis
independentes nos fatores τ_r e τ_s. Entre os 24×24=576
pares possíveis, **nenhum** envia a fibra afim completa
A₂ exatamente em A₃, incluindo a translação determinada
pelas origens.

CI 53142626535: sucesso, com enumeração exata dos 24
elementos e dos 576 pares.

## Interpretação

A equivalência afim abstrata de AH.805 não é realizada
pela ação natural de Isom(β) sobre Hom(V,T), nem mesmo
permitindo escolher independentemente uma ação para cada
gerador D8. Portanto, a equivalência construída não é
compatível com essa classe específica de mudanças
estruturais de coordenadas.

## Limites

O teste cobre a imagem finita de Isom(β) no módulo H.
Não cobre todas as automorfias integrais dos normalizadores,
nem transformações fora do modelo de ação φ↦BφA⁻¹.
Assim, não prova inexistência de qualquer equivalência
admissível mais ampla, não decide cisão integral e não
implica resultado topológico sobre C15. Wh(C15) permanece
em aberto.


## Errata metodológica — AH.824

O teste de 576 ações admissíveis continua correto para
os conjuntos de soluções da relação isolada SRSR=1
definidos em AH.802. Porém, esses conjuntos não são
famílias de seções D8: AH.824 encontrou zero
levantamentos com R⁴=1 e zero com S²=1 nos blocos
livres fixados. Portanto, a interpretação em termos
de equivalência de famílias de seções é retirada.
CI 53152377342.
