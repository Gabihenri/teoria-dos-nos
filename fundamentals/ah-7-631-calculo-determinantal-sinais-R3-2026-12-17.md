# AH.7.631 — cálculo determinantal dos sinais a partir da rotação orientada

**Data:** 17/12/2026  
**Escopo:** fixture sintética canônica AH.7.603; extensão do verificador AH.7.601–630.

## 1. Convenção formal usada

Em cada crossing, a tupla `rotation` é interpretada como a ordem anti-horária dos quatro darts incidentes, relativamente à orientação positiva do plano. A orientação de cada strand é percorrida do porto com direção (+1) ao porto com direção (-1).

O verificador percorre cada caminho orientado e identifica, em cada crossing, o dart que aponta para a frente da strand. Esse dart representa a direção da tangente orientada no crossing. O dart oposto representa a direção contrária.

Para tangentes transversais (t_o,t_u), a convenção é:
\[
\operatorname{sgn}=\operatorname{sign}\det(t_o,t_u).
\]
Na rotação anti-horária, o determinante é positivo quando o raio tangente da strand under aparece no intervalo cíclico aberto de meia-volta anti-horária entre o raio tangente da strand over e seu raio oposto; caso contrário, é negativo. Como os quatro darts alternam as duas strands, esse teste é determinado pela posição cíclica.

## 2. Implementação

Foi adicionada a função `_forward_dart_at_crossings`, que reconstrói o dart tangente à orientação de cada strand em cada crossing. A função `_oriented_crossing_sign` calcula o sinal a partir:
- da rotação cíclica dos quatro darts;
- da orientação derivada do caminho entre os portos;
- da strand declarada como over.

O validador agora:
1. recalcula o sinal em cada crossing, tanto antes quanto depois;
2. rejeita sinal declarado incompatível com o determinante calculado;
3. exige conservação do sinal em cada crossing identificado durante o R3.

A relação over/under continua verificada contra a ordem global de alturas declarada. A ordem de alturas não é inferida da rotação plana.

## 3. Testes acrescentados

Foram acrescentados testes para:
- os três sinais positivos da fixture AH.7.603, antes e depois;
- inversão da orientação de uma strand: inverte os dois sinais incidentes;
- inversão de duas strands: preserva o sinal do crossing entre elas e inverte os outros dois;
- inversão das três strands: preserva os três sinais;
- espelhamento da rotação: inverte os três sinais;
- troca over/under em um crossing: inverte somente o sinal daquele crossing.

Os testes foram escritos, mas **não executados**. A consulta retornou uma execução de Actions (`Verify AH.7.411-413 Canonical Nielsen Cycles`, run 50200948535), que é de outro conjunto de verificadores e não executa estes testes R3. Portanto, não há execução nem aprovação de CI para AH.7.631.

## 4. Hipóteses e limites

A computação é válida sob a convenção explícita de que cada tupla de rotação nos crossings está listada em sentido anti-horário. A estrutura de rotação é combinatória; ela não fornece ângulos métricos, mas, para quatro raios transversais alternados, a ordem cíclica orientada e a escolha dos raios tangentes orientados determinam o sinal do determinante.

Permanecem fora do escopo:
- provar que uma transcrição de figura possui a rotação anti-horária fornecida;
- reconstruir geometricamente a ordem de alturas a partir de uma sombra;
- provar isotopia geométrica relativa à fronteira;
- provar ausência de arcos/crossings adicionais;
- generalizar o contrato para todas as variantes de orientação/rotação sem normalização explícita;
- associar esta fixture sintética aos painéis G2.

**Veredito:** o verificador agora recalcula sinais orientados a partir da rotação e dos caminhos das strands, sob a convenção anti-horária declarada, e compara antes/depois. Testes e CI pendentes. G2 permanece não homologada nem refutada.
