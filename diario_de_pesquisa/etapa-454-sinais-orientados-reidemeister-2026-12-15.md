# Etapa 454 — sinais orientados nos movimentos de Reidemeister — 15/12/2026

## 1. Objetivo

Dar conteúdo explícito às convenções de orientação e sinal nos modelos locais de RI, RII e RIII da Etapa 452. O foco é distinguir o que decorre de determinantes tangentes calculáveis do que exige o teorema topológico global.

## 2. Convenção

Orientamos o plano por \((x,y)\). Em cada cruzamento orientado \(c\), sejam \(v_{\rm sup}\) e \(v_{\rm inf}\) os vetores tangentes orientados dos ramos superior e inferior. Definimos
\[
\varepsilon(c)=\operatorname{sgn}\det(v_{\rm sup},v_{\rm inf}).
\]
Esta é a convenção adotada nesta trilha. Uma fonte que use a ordem inversa dos vetores atribuirá os sinais opostos; as afirmações de oposição em RII e preservação em RIII não dependem dessa troca global de convenção.

## 3. Tipo I (RI)

No modelo da Etapa 452,
\[
p_t(s)=(s^2-t,s^3-st).
\]
Para \(t=1\), os parâmetros do cruzamento são \(s=1\) e \(s=-1\). O ramo \(s=1\) está acima, pois a coordenada espacial é \(z=s\). As tangentes projetadas são
\[
v_{\rm sup}=p'_1(1)=(2,2),\qquad
v_{\rm inf}=p'_1(-1)=(-2,2).
\]
Logo
\[
\det(v_{\rm sup},v_{\rm inf})=8>0,
\qquad \varepsilon(c)=+1.
\]
Se invertermos a orientação da componente, ambos os vetores mudam de sinal e o determinante permanece 8. Portanto, a reversão da orientação de uma componente não troca o sinal de um cruzamento próprio. A reflexão no plano, por outro lado, inverte a orientação ambiente do plano e troca o sinal.

O modelo escolhido cria o kink positivo. O kink de sinal oposto é obtido pela reflexão local apropriada. RI pode, portanto, criar ou remover um cruzamento próprio de sinal positivo ou negativo; o sinal não é uma contribuição de cruzamento misto para o número de enlace.

## 4. Tipo II (RII)

No modelo da Etapa 452, o ramo superior tem tangente orientada \(v_{\rm sup}=(1,0)\). O ramo inferior é \(C_1(r)=(r,r^2-t)\), com tangente \((1,2r)\). Para \(t=1\), os cruzamentos ocorrem em \(r=+1\) e \(r=-1\):
\[
\det((1,0),(1,2))=2,\qquad
\det((1,0),(1,-2))=-2.
\]
Assim, os dois cruzamentos criados têm sinais opostos.

A reversão da orientação de apenas um dos dois arcos troca simultaneamente os sinais dos dois cruzamentos. A reversão de ambos preserva os sinais. Em todos os quatro casos, a oposição é mantida. Portanto, a soma dos sinais do par é zero independentemente das orientações escolhidas para os arcos.

Este é o mecanismo local que sustenta a invariância do número de enlace sob RII quando os dois ramos pertencem a componentes distintas. Se os dois ramos pertencem à mesma componente, ambos são cruzamentos próprios e não entram na soma de cruzamentos mistos.

## 5. Tipo III (RIII)

No modelo da Etapa 452, os três ramos têm alturas ordenadas e tangentes:
\[
\gamma_1:\ (1,0),\qquad
\gamma_2:\ (0,1),\qquad
\gamma_3:\ (1,1),
\]
com \(\gamma_1\) acima de \(\gamma_2\), e \(\gamma_2\) acima de \(\gamma_3\). Os sinais são:

| Cruzamento | Ramo superior | Ramo inferior | Determinante | Sinal |
|---|---|---|---:|---:|
| \(\gamma_1,\gamma_2\) | \(\gamma_1\) | \(\gamma_2\) | \(1\) | \(+1\) |
| \(\gamma_1,\gamma_3\) | \(\gamma_1\) | \(\gamma_3\) | \(1\) | \(+1\) |
| \(\gamma_2,\gamma_3\) | \(\gamma_2\) | \(\gamma_3\) | \(-1\) | \(-1\) |

Durante o evento RIII, os três cruzamentos continuam existindo em ambos os lados do instante singular. O que muda é a ordem dos pontos de cruzamento ao longo do ramo móvel; as relações de altura e os vetores tangentes locais permanecem os mesmos. Portanto, a lista de sinais é \((+1,+1,-1)\) antes e depois.

Reverter a orientação de um ramo troca os sinais dos dois cruzamentos incidentes a esse ramo; reverter dois ramos aplica a regra duas vezes. O programa enumera as oito escolhas de reversão dos três ramos e registra os sinais correspondentes, sem alterar a conclusão de que cada cruzamento individual conserva seu sinal ao atravessar o evento.

## 6. Síntese das regras locais

| Movimento | Cruzamentos envolvidos | Efeito sobre os sinais |
|---|---|---|
| RI | Um cruzamento próprio | Cria/remove um sinal \(+1\) ou \(-1\) |
| RII | Dois cruzamentos | Sinais opostos; soma zero |
| RIII | Três cruzamentos | Cada sinal é preservado |

As regras acima referem-se à convenção explicitada e aos modelos locais regulares. Isotopias planares preservam os sinais porque preservam a orientação do plano e a informação de sobre/baixo.

## 7. Auditoria computacional

O verificador calcula determinantes inteiros, sem aproximações numéricas:
- RI: determinante \(8\), e invariância sob reversão simultânea das duas tangentes;
- RII: determinantes \(2\) e \(-2\), com as quatro escolhas de orientação dos dois arcos;
- RIII: sinais \(+1,+1,-1\) antes/depois, além da enumeração das oito escolhas de orientação dos ramos.

O certificado verifica dados tangentes dos modelos declarados. Não é um leitor geral de diagramas nem substitui a demonstração do teorema de Reidemeister.

## 8. Classificação

- **Estabelecido nesta etapa:** sinais locais calculados exatamente nos modelos de RI, RII e RIII.
- **Consequência:** RII acrescenta/remove contribuição assinada total zero para cruzamentos mistos; RIII conserva os sinais e os pares de componentes; RI afeta apenas cruzamento próprio.
- **Limite:** não se afirma que o código reconheça diagramas arbitrários nem que prove a genericidade global.
- **Originalidade/prioridade:** nenhuma alegação. São verificações elementares de convenções clássicas.
- **Bibliografia:** preliminar, em continuidade às referências das Etapas 171–175 e às provas suave/PL do repositório.

## Arquivos

- Verificador: \`scripts/borromean_stage454_oriented_reidemeister_signs.py\`
- Certificado: \`certificados/borromean_stage454_oriented_reidemeister_signs.json\`
- Workflow: \`.github/workflows/borromean-stage454.yml\`

**Status:** aguardando CI.
