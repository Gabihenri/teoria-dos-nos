# Etapa 292 — Derivação local da rotação e da conjugação de Wirtinger — 15/12/2026

## Objetivo

Substituir a calibração declarada na Etapa 291 por uma derivação local, com convenções explícitas, e testar as inversões de orientação dos ramos e do plano.

## Modelo local

Considere um disco orientado e um cruzamento transversal. O ramo superior tem tangente orientada
\[
t_O=(s_O,0),\qquad s_O\in\{\pm1\},
\]
e o ramo inferior tem
\[
t_U=(0,s_U),\qquad s_U\in\{\pm1\}.
\]
A orientação do plano é \(p\in\{\pm1\}\), com \(+1\) representando a orientação anti-horária usual. Os quatro darts são os raios
\[
O_{out}=t_O,\quad O_{in}=-t_O,\quad
U_{out}=t_U,\quad U_{in}=-t_U.
\]

Fixamos a convenção de meridianos positivos pela regra da mão direita em relação à normal orientada do plano, e percorremos o ramo inferior de \(U_{in}\) para \(U_{out}\). Na convenção algébrica de Wirtinger adotada, definimos \(\epsilon=+1\) pela relação
\[
u_{out}=o\,u_{in}\,o^{-1},
\]
e \(\epsilon=-1\) por
\[
u_{out}=o^{-1}u_{in}o.
\]

## Derivação da ordem cíclica

O determinante orientado é
\[
\det(t_O,t_U)=s_Os_U.
\]
Ao ler os raios na orientação escolhida do disco, a ordem cíclica iniciada em \(U_{in}\) é
\[
(U_{in},O_{out},U_{out},O_{in})
\]
quando \(p\det(t_O,t_U)>0\), e a ordem inversa
\[
(U_{in},O_{in},U_{out},O_{out})
\]
quando \(p\det(t_O,t_U)<0\).

Com a convenção de laços meridianos e percurso inferior fixada acima, a regra local de Wirtinger associa a primeira ordem à conjugação por \(o\), e a segunda à conjugação por \(o^{-1}\). Portanto,
\[
\boxed{\epsilon=p\,\operatorname{sgn}\det(t_O,t_U).}
\]
Isto demonstra a calibração local no modelo escolhido; não é uma leitura independente da figura rasterizada.

## Testes de inversão

O verificador scripts/borromean_local_wirtinger_rotation.py enumera as oito combinações de orientação do plano, ramo superior e ramo inferior. Confirma:
- inverter exatamente um dos três dados muda o sinal de \(\epsilon\) e inverte a rotação local;
- inverter simultaneamente os dois ramos preserva \(\epsilon\) e a ordem cíclica rotulada;
- em todos os casos, a ordem de darts calculada coincide com a regra algébrica declarada.

O certificado JSON registra as oito linhas da tabela de verdade e os limites da inferência.

## O que foi e o que não foi concluído

**Demonstrado no modelo local:** a correspondência entre o sinal do determinante orientado, a ordem cíclica e a forma de conjugação, uma vez fixadas a orientação do plano, as orientações dos ramos, o meridiano positivo e o sentido de percurso do ramo inferior.

**Não demonstrado nesta etapa:** que a imagem publicada de Meilhan fornece, sem ambiguidade de leitura, os seis determinantes tangenciais e a orientação absoluta do plano. A nota de rodapé fixa o sentido positivo dos meridianos, mas não substitui a transcrição independente de todas as tangentes. Por isso, a seleção da máscara 7 da Etapa 291 continua condicional à convenção e não deve ser promovida a identificação geométrica independente.

**Terminologia:** \(\epsilon\) é expoente de conjugação de Wirtinger. Não é writhe. Para calcular writhe é necessário declarar também a convenção de sinal de cruzamento e relacioná-la explicitamente às orientações 3D e à projeção.

A correspondência da cúspide *knot strand* com um dos meridianos nomeados \(m_1,m_2,m_3\) permanece em aberto.

## Próximo passo

Fazer uma auditoria geométrica independente do diagrama de Meilhan: transcrever as orientações dos três componentes e os quatro darts em cada cruzamento, registrar os determinantes tangenciais com a orientação do plano explicitada e comparar a tabela obtida com os seis expoentes das relações. Só depois decidir se a figura seleciona uma das duas rotações esféricas sem hipótese adicional.
