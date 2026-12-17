# Etapa 583-CZ.3-AH.7.331 — classificação exata pela incidência dos geradores

**Data:** 17/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos` — branch `main`  
**Base:** testemunha AH.7.322; relaxação AH.7.330.

## 1. Modelo de incidência

Seja (X=B_i) o conjunto dos três elementos residuais, com (|X|=3), e sejam (G_1,G_2,G_3) os três geradores internos distintos do gerador redundante (B_i). Para cada (x\in X), define-se seu conjunto de incidência
\[
D_x=\{j\in\{1,2,3\}:x\in G_j\}.
\]
Como os três geradores, em conjunto, precisam cobrir (X), cada (D_x) é não vazio. Há exatamente (7^3=343) atribuições ordenadas possíveis para os três conjuntos (D_x).

Para uma escolha (K\subseteq\{1,2,3\}), o rótulo residual é
\[
R(K)=\{x\in X:K\cap D_x=\varnothing\}.
\]
As escolhas com (R(K)=\varnothing) são coberturas sem o gerador redundante; as demais são essenciais quando a adição de (B_i=X) completa a cobertura.

## 2. Classificação exata condicionada a seis essenciais

Foram enumeradas as 343 atribuições. Exatamente 90 produzem seis subconjuntos essenciais, isto é, exatamente dois dos oito subconjuntos (K) cobrem (X) sem (B_i).

Distribuição do número de rótulos residuais distintos nas 90 configurações:

| Rótulos distintos | Configurações |
|---:|---:|
| 3 | 36 |
| 4 | 18 |
| 5 | 36 |
| 6 | 0 |

Logo, **no modelo de incidência exata de três elementos por três geradores, condicionado a seis subconjuntos essenciais, o máximo é cinco rótulos distintos**.

## 3. Recuperação da testemunha AH.7.322

Na testemunha, usando a ordem dos geradores (B_8,B_9,B_{10}):
\[
D_8=\{B_{10}\},\quad
D_9=\{B_8,B_9\},\quad
D_{10}=\{B_8\}.
\]
As máscaras correspondentes são ((4,3,1)). O enumerador recupera cinco rótulos distintos, como no certificado AH.7.322.

## 4. Relação com AH.7.329 e AH.7.330

AH.7.329 demonstrou máximo cinco para o esqueleto particular da testemunha, impondo restrições específicas das fibras. AH.7.330 mostrou que a transversalidade abstrata permite seis rótulos. AH.7.331 restaura a incidência real entre os três elementos e os três geradores e, nessa classe finita, volta a obter o limite cinco.

## 5. Escopo e lacunas

O resultado é uma classificação exaustiva de (7^3) padrões de incidência sob a condição de exatamente seis subconjuntos essenciais. Ele não codifica, por si só, a unicidade da fatia externa nem a realização de todas as fibras da família completa de dez geradores. Também não trata diretamente esqueletos com outra quantidade ou disposição de coberturas essenciais.

Assim, AH.7.331 é um lema finito de incidência para o caso de três elementos residuais e três geradores internos. Não se declara ainda um limite global para todas as famílias admissíveis.

## 6. Verificação

O script `scripts/verify_stage583cz3ah7_331_incidence_classification.py` percorre as 343 atribuições, seleciona as 90 com exatamente seis subconjuntos essenciais, calcula os rótulos diretamente e verifica a distribuição exata. Três testes verificam a contagem, o máximo e a recuperação da incidência AH.7.322.

**Estado:** classificação finita exaustiva concluída; homologação CI pendente.

## 7. CI e homologação

A execução GitHub Actions [50035457970](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50035457970) concluiu com sucesso. O enumerador das 343 incidências e os três testes automatizados passaram.

**AH.7.331 homologada pela CI**, dentro do escopo explicitado nesta etapa: classificação de incidência de três elementos residuais por três geradores, condicionada a seis subconjuntos essenciais.
