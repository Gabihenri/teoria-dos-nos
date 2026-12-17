# Etapa 583-CZ.3-AH.7.333 — classificação do caso com sete subconjuntos essenciais

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** lema de incidência AH.7.332.

## 1. Condição de sete subconjuntos essenciais

Com três geradores não redundantes, há oito subconjuntos (K\subseteq\{1,2,3\}). Se sete são essenciais, exatamente um subconjunto cobre os três elementos residuais sem o gerador redundante.

A família de coberturas é crescente por inclusão. Portanto, o único subconjunto cobertor precisa ser o conjunto total:
\[
K=\{1,2,3\}.
\]
Assim, nenhum par de geradores cobre os três elementos. Para cada par omitido, deve existir um elemento residual que só pertença ao gerador omitido. Como há exatamente três elementos, isso força, após permutação,
\[
D_1=\{1\},\quad D_2=\{2\},\quad D_3=\{3\}.
\]

## 2. Enumeração exata

O script percorre as (7^3=343) atribuições não vazias de incidência e seleciona as que têm exatamente sete subconjuntos essenciais.

Resultado:
- exatamente 6 configurações;
- são as 6 permutações dos três conjuntos unitários;
- a única cobertura é ({1,2,3});
- as sete escolhas essenciais produzem sete rótulos residuais distintos.

Distribuição: 6 configurações com sete rótulos distintos; nenhuma com menos.

## 3. Consequência matemática

O caso de sete subconjuntos essenciais é rígido: cada elemento residual pertence a exatamente um dos três geradores não redundantes. Os rótulos são os sete subconjuntos não vazios de (X), em alguma ordem, e são todos distintos.

Logo, o limite sete é atingido no modelo de incidência de três por três. Isso não demonstra que a configuração seja realizável com a estrutura completa de dez geradores, as fibras prescritas e a fatia externa única.

## 4. Relação com AH.7.332

AH.7.332 trata exatamente seis subconjuntos essenciais e prova máximo cinco rótulos. AH.7.333 trata sete subconjuntos essenciais e mostra que, nesse caso, sete rótulos são forçados no modelo de incidência.

Os dois resultados separam nitidamente os regimes:
- 6 essenciais (Rightarrow) no máximo 5 rótulos;
- 7 essenciais (Rightarrow) exatamente 7 rótulos no modelo reduzido.

A questão central passa a ser determinar quais desses regimes podem ocorrer em componentes de famílias admissíveis com todas as restrições de fibras e incidências.

## 5. Verificação

O script `scripts/verify_stage583cz3ah7_333_seven_essential_classification.py` enumera as 343 incidências, confirma as seis permutações unitárias e verifica os sete rótulos distintos. Três testes cobrem as contagens, os rótulos e a forma rígida das incidências.

**Estado:** classificação finita registrada; CI pendente.

## 6. CI e homologação

A execução GitHub Actions [50035875766](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50035875766) concluiu com sucesso. O enumerador das 343 incidências e os três testes automatizados passaram.

**AH.7.333 homologada pela CI**, no escopo da classificação de três elementos residuais por três geradores não redundantes.
