# Etapa 583-CZ.3-AH.7.311 — primeiro ciclo essencial com seis geradores

**Data:** 17/12/2026  
**Branch:** main  
**Base:** censo 5×5 AH.7.310.

## 1. Resultado central

Encontramos uma família admissível de seis geradores cuja subfamília de coberturas i-essenciais contém um ciclo de comprimento quatro. Isso mostra que o resultado finito da AH.310 — no máximo dois vértices essenciais em dimensão cinco — não se estende ingenuamente à dimensão seis.

A família, em máscaras no universo U={1,2,3,4,5,6}, é:
\[
(B_1,\ldots,B_6)=(16,8,32,27,33,61),
\]
isto é:
\[
\begin{aligned}
B_1&=\{5\},&B_2&=\{4\},&B_3&=\{6\},\\
B_4&=\{1,2,4,5\},&B_5&=\{1,6\},&
B_6&=\{1,3,4,5,6\}.
\end{aligned}
\]

A família é cobradora, pois a união é U. É conectada: B6 intersecta cada um dos outros cinco geradores. Tem C4, pois:
\[
B_4\cap B_6=\{1,4,5\},
\]
de cardinalidade três.

## 2. Fibra dupla inferior e fatia externa única

Considere:
\[
Y=\{1,4,5,6\},\qquad Z=\{1,2,4,5,6\}.
\]
A fibra inferior é exatamente:
\[
\boxed{\Phi^{-1}(Y)=\{\{1,2,5\},\{1,2,3,5\}\}.}
\]
Logo S={1,2,5}, o índice redundante é i=3, e I=S∪{3}={1,2,3,5}.

Os índices externos são 4 e 6. Seus resíduos fora de Y são:
\[
B_4\setminus Y=\{2\},\qquad B_6\setminus Y=\{3\}.
\]
Como Z\\Y={2}, a única cobertura externa é:
\[
\boxed{J=\{4\}.}
\]
A cobertura externa não é apenas única entre as mínimas: enumerando todos os subconjuntos dos índices externos, exatamente J={4} produz o resíduo desejado.

## 3. Doze coberturas internas e ciclo essencial

As coberturas internas K⊆I para as quais:
\[
\Phi(K\cup J)=Z
\]
são, em máscaras binárias:
\[
\mathcal K_J=
\{4,5,6,7,16,17,18,19,20,21,22,23\}.
\]
O grafo completo de trocas é conexo, como previsto pelo lema geral de monotonicidade da AH.310.

As coberturas i-essenciais — aquelas que contêm i=3, mas deixam de cobrir quando i é removido — são:
\[
\boxed{\mathcal E_J=\{4,5,6,7\}.}
\]
Em índices de geradores:
\[
\{\{3\},\{1,3\},\{2,3\},\{1,2,3\}\}.
\]

O grafo induzido por esses quatro vértices tem exatamente as arestas:
\[
\{4,5\},\{4,6\},\{5,7\},\{6,7\}.
\]
Portanto é um ciclo C4:
\[
\boxed{4\to5\to7\to6\to4.}
\]
Cada vértice essencial tem grau dois. O ciclo não é apenas um subgrafo: é o grafo essencial induzido inteiro.

## 4. Comparação com as etapas anteriores e minimalidade

- AH.310: censo exato de todas as 534.290 incidências de fatia externa única em famílias 5×5 admissíveis; nenhum subgrafo essencial tinha ciclo, e havia no máximo dois vértices essenciais.
- AH.311: família 6×6 admissível com quatro vértices essenciais formando C4.

Assim, **dentro da classe investigada** (famílias conectadas, cobridoras, com C4, fibra inferior dupla e fatia externa única), seis geradores são o menor tamanho possível para um ciclo essencial: a ausência em dimensão cinco vem do censo exaustivo AH.310, e a existência em dimensão seis vem do certificado desta etapa.

Isto não afirma minimalidade para variantes diferentes da definição de fatia externa ou para outras classes de famílias.

## 5. Multiplicidade e energia global

A fibra de Z tem doze representações:
\[
|\Phi^{-1}(Z)|=12.
\]
Na família completa, a distribuição de tamanhos das fibras é:
- oito fibras de tamanho 1;
- quatro fibras de tamanho 2;
- uma fibra de tamanho 4;
- uma fibra de tamanho 12;
- duas fibras de tamanho 16.

Portanto:
\[
D=4,
\]
e
\[
P=(4-1)(4-3)+(12-1)(12-3)
+2(16-1)(16-3)=492.
\]
Logo:
\[
\boxed{P-D=488.}
\]
A testemunha tem grande folga global; o ciclo essencial, por si só, não é uma testemunha de falha de P≥D.

## 6. Estado lógico

**Certificado exato:** família admissível 6×6; fibra dupla inferior; fatia externa única; lista completa das doze coberturas internas; ciclo C4 induzido nos quatro vértices essenciais; fibra superior de tamanho 12; valores globais P=492 e D=4.

**Conclusão combinatória:** a topologia cíclica da AH.309 já ocorre com seis geradores, e é mínima em número de geradores dentro da classe coberta pelo censo AH.310.

**Ainda aberto:** se existe limite para o número de vértices essenciais em dimensão m; se ciclos essenciais têm uma classificação; e se essa estrutura pode ser convertida em uma alocação global de capacidade que prove P≥D.

## 7. Artefatos

- Verificador: scripts/verify_stage583cz3ah7_311_six_generator_essential_cycle.py
- Testes: scripts/tests/test_stage583cz3ah7_311_six_generator_essential_cycle.py
- Workflow: .github/workflows/verify-stage583cz3ah7-311.yml

## 8. Próxima etapa AH.7.312

Investigar a estrutura além do primeiro ciclo:
1. procurar famílias 6×6 com mais de quatro vértices essenciais;
2. procurar subgrafos essenciais com mais de um ciclo ou grau maior que dois;
3. classificar as estruturas por tamanho de I, número de fatias externas e multiplicidade n_Z;
4. verificar se a presença de C4 essencial força uma fibra superior grande ou alguma reserva de capacidade global.

A conjectura P≥D e a conjectura principal continuam abertas.
