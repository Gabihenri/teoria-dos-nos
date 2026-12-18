# AH.7.622 — confronto visual do emparelhamento G5 com a transição residual de G2

**Data:** 17/12/2026  
**Fonte primária:** Carmi–Cohen, arXiv:2606.22410v1, HTML oficial, §5.6 (G2) e (G5)–(G6).

## 1. Imagens inspecionadas

Foram abertas diretamente no HTML oficial:
- `omega_4.png`, imagem do estágio global após as duas remoções R1 em G2: https://arxiv.org/html/2606.22410v1/omega_4.png
- `G3.png`, imagem associada ao padrão de emparelhamento R2 fixado em (G5)–(G6): https://arxiv.org/html/2606.22410v1/G3.png

A inspeção é visual e não constitui uma transcrição de grafo planar nem de PD.

## 2. Observação da imagem G5

A imagem `G3.png) apresenta o padrão geométrico de emparelhamento R2 a que o texto de G5 se refere. O texto diz que o padrão é fixado e que os crossings emparelhados recebem sinais opostos, enquanto um único crossing não emparelhado sobrevive.

A imagem contém arcos orientados e cruzamentos distribuídos ao longo do bloco residual. Entretanto, a figura, isoladamente, não rotula os crossings por (z_1,z_2,z_3), não fornece uma lista de coordenadas do cubo, e não estabelece uma identificação com os crossings do diagrama G2.

## 3. Observação da imagem omega_4

A imagem `omega_4.png) mostra o diagrama global de G2 após as duas remoções R1:
- as regiões extremas continuam assinaladas por círculos verdes;
- os fios orientados conectam as regiões extremas através do trecho central;
- a figura não apresenta IDs persistentes para os crossings do twist;
- não há marcação visual explícita que associe o par R2 da transição seguinte a um par específico da figura G5.

Os círculos verdes pertencem à apresentação das operações extremas de G2; não devem ser reinterpretados como a marcação do emparelhamento de G5.

## 4. Comparação e limite de inferência

O texto de G5 fixa um emparelhamento R2; o texto de G2 insere um par R2 de sinais ((s,-s)). Para (L=3), ambos admitem abstratamente um par oposto e um singleton. A inspeção das duas imagens, porém, não fornece uma identificação comum dos crossings.

Em particular, não foi possível estabelecer:
1. qual crossing de `omega_4) corresponde ao singleton do padrão G5;
2. quais dois crossings correspondem ao par R2 fixo de G5;
3. se a posição espacial do par em G5 coincide com a inserção em `omega_4\to\omega_5);
4. uma bijeção de portos/arcos que transporte a orientação e o over/under;
5. uma isotopia relativa à fronteira que realize essa correspondência.

Não se deve concluir que a permutação abstrata de AH.7.621 seja induzida por uma isotopia apenas porque as duas figuras exibem padrões com pares de sinais opostos.

## 5. Resultado refinado

- **Confirmado pela fonte textual:** G2 insere um par cancelável ((s,-s)) no twist residual; G5 fixa outro padrão de emparelhamento R2.
- **Confirmado visualmente:** existem diagramas esquemáticos separados para a operação G2 e para o padrão G5.
- **Não confirmado:** a identidade geométrica entre o par inserido em G2 e o par fixado em G5, mesmo para (L=3).
- **Não certificado:** a bijeção de coordenadas da sombra marcada e a isotopia relativa à fronteira.

A conclusão de AH.7.621 permanece: há compatibilidade combinatória por permutação abstrata para (L=3), mas não há correspondência geométrica demonstrada. Para (L\geq5) ímpar, a identificação com os estados (Z^\pm) de G5 continua impossível por contagem.

## 6. Veredito

A comparação visual não promove a hipótese de identificação G2–G5. O padrão de G5 serve como referência estrutural, mas a fonte não fornece, nas figuras inspecionadas, rótulos comuns ou uma bijeção geométrica entre as coordenadas.

**G2 permanece não homologada e não refutada.** A coerência textual e a contabilidade de sinais permanecem intactas; a geometria do R2 e a reindexação da sombra continuam sem certificação independente.

## 7. Próximo passo

Abandonar, por ora, a tentativa de identificar G2 com o emparelhamento G5. Voltar à própria definição do cubo residual (Q_\rho) e formalizar o que significa uma reindexação legítima: uma bijeção entre conjuntos de crossings de sombras marcadas, acompanhada de preservação da estrutura planar, das orientações e da informação over/under quando aplicável. Em seguida, verificar quais dessas propriedades a frase “after reindexing” realmente exige.
