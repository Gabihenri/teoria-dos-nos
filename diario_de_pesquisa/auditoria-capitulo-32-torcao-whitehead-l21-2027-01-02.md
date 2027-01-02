# Auditoria e conversão LaTeX — Capítulo 32: torção em L(21,1)

Data: 02/01/2027  
Fonte: `docs/pesquisa/32-torcao-whitehead-autoequivalencias-lens-c21.md`  
Blob SHA: `40b0965479c060c634fd7c16937589ff15e2e28a`  
Registro técnico: AH.7.450-C21.

## Auditoria matemática

- (a^2equiv1pmod{21}) tem soluções (1,8,13,20), em órbitas ({1,20}) e ({8,13}).
- Para (a=8), (F_3=F_1^2-3N), com (F_1=1+t+cdots+t^7) e (N=1+t+cdots+t^{20}).
- As identidades de cadeia ((t-1)F_1=t^8-1) e ((t-1)F_3=(t^8-1)F_2) foram preservadas.
- A fonte dá inverso integral (G), com (F_3Gequiv1pmod{t^{21}-1}), e determinante de multiplicação igual a 1. Isso prova a unidade integral. O verificador é uma confirmação computacional por aritmética inteira exata.
- Sob as convenções Davis–Kirk explicitadas nos registros AH.7.405 e AH.7.410, a torção é ([F_3]^{-1}). A aplicação do teorema de Higman, com (F_3(1)=1) e (F_3
epm t^j), dá ordem infinita.
- A simetria (amapsto-a) transfere a mesma classe para (a=13); (a=1,20) têm torção zero segundo a fonte.

## Classificação epistemológica

- **Demonstrado algebricamente:** inverso integral e propriedade de unidade de (F_3), identidades de cadeia.
- **Verificado computacionalmente:** multiplicação cíclica e determinante pelo script AH.7.450.
- **Condicional às convenções citadas:** identificação da torção dos representantes com ([F_3]^{-1}).
- **Em aberto:** base integral de (Wh(C_{21})), coordenadas integrais da torção e classificação geral dos homeomorfismos de (L(21,1)).

## Integração

Criado `latex/volume-I/chapters/ch32-whitehead-torsion-lens-21.tex` e integrado ao mestre após o Capítulo 31. A conversão não extrapola o exemplo C21 para uma lei geral.

## Ressalvas

AH.854 permanece não homologada; AH.886 está homologada somente no escopo estrito de censo de cruzamentos projetados; a identificação da colagem original C15 e sua torção em (Wh(C_{15})) continuam em aberto. O Capítulo 32 não resolve essas questões.
