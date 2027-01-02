# Auditoria e síntese LaTeX — Capítulo 33: modelo espacial de Reidemeister III

Data: 02/01/2027  
Fonte real: `docs/pesquisa/33-modelo-espacial-explicito-reidemeister-III.md`  
Blob SHA: `45e8f2388337060dc357efd9ea9a8d2f50d71699`.

## Decisão editorial

Criada síntese LaTeX, não conversão integral do dossiê AH. O capítulo técnico reúne demonstrações analíticas, certificados racionais, resultados negativos de construções específicas e pontes PL. A síntese conserva essa separação.

## Auditoria matemática

1. **Modelo normal-form:** os fios (A(x)=(x,0,1)), (B(x)=(x,x,0)), (C_t(x)=(x,-x+t,-1)) são disjuntos no espaço por terem alturas constantes distintas.
2. **Isotopia ambiente explícita:** (F_t(x,y,z)=(x,y+t z(z-1)/2,z)) tem inversa explícita, jacobiano 1, fixa A e B e leva (C_0) a (C_t). O ponto triplo em (t=0) é apenas projetado.
3. **Versão compacta:** o campo suave compacto-suportado produz fluxo identidade perto da fronteira do bloco e realiza o movimento no sub-tangle central. A existência global do fluxo no intervalo decorre da suavidade e suporte compacto, não apenas do script.
4. **Fronteira marcada:** AH.866 detecta que o primeiro cisalhamento compacto não fixa os extremos de C. AH.867 corrige a família com fator (1-4x^2); AH.868 prova por monotonicidade o censo no intervalo, não por amostragem.
5. **Correspondência com TN-V-008:** AH.859/869/870 verificam assinaturas combinatórias e orientadas; AH.863/871 fornecem reparametrizações PL individuais; AH.873–875 constroem mapas de fronteira em cartas apropriadas. AH.876 certifica que o mapa específico de leque de seis extremos não transporta os traços interiores completos.
6. **Ponte espacial:** AH.881 certifica separação espacial da candidata PL; AH.882–883 constroem a ponte por isotopia de arcos no disco e faixas verticais disjuntas; AH.884 fornece interpolação explícita PL–curva analítica corrigida. Não há alegação de conjugação ponto a ponto ou de uma única fórmula fechada para toda a isotopia composta.

## Classificação epistemológica

- **Demonstrado analiticamente:** isotopia ambiente do modelo normal-form; versão compactamente suportada no domínio central; família corrigida relativa aos seis extremos; argumento de monotonicidade para um cruzamento de cada par no intervalo.
- **Verificado computacionalmente:** identidades racionais, cruzamentos, ordens, sinais, alturas, reparametrizações PL, mapas de fronteira e certificados AH em seus domínios declarados.
- **Demonstrado por composição topológica com teoremas PL:** ponte ambiente entre tangles extremos SVG TN-V-008 e representante normal-form, via AH.881–884, no escopo declarado.
- **Negativo específico:** AH.876 refuta o mapa de leque de seis extremos testado; não refuta toda possível ponte.
- **Em aberto:** igualdade/conjugação ponto a ponto das parametrizações, fórmula única explícita para a isotopia composta, e qualquer extrapolação para movimentos I/II ou para a colagem C15.

## Integração

Criado `latex/volume-I/chapters/ch33-explicit-spatial-reidemeister-iii.tex` e integrado ao mestre após o Capítulo 32.

## Ressalvas

AH.854 permanece não homologada; AH.886 mantém apenas seu escopo estrito de censo projetado. A colagem geométrica original C15 e sua torção em (Wh(C_{15})) permanecem em aberto. O Capítulo 33 não altera essas conclusões.
