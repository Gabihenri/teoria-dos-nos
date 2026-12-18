# Etapa 583-CZ.3-AH.7.457 — reconciliação do ledger externo de portos com os códigos PD de G2

**Data:** 18/12/2026  
**Branch:** `research/ah7-457-g2-port-pd-reconciliation`  
**Base:** `main` no commit `f41ed6db5c4a1ad3dd315d4bfb01298cd037fcc7`.

## 1. Atualização paralela incorporada como contexto

Antes desta etapa, foi consultada a `main`. Ela contém uma reauditoria comparativa das páginas 45–46 e da objeção externa de Caleb Barnett. A presente etapa não reescreve aquela análise nem substitui as PRs draft AH.7.453–456. Ela cria um teste específico de consistência entre o ledger de portos externo já importado e os três códigos PD externos.

## 2. Fechamento correto para comparação

O teste utiliza o fechamento horizontal declarado na auditoria externa:
- `a:1 ↔ c:1`;
- `b:3 ↔ d:3`.

Não utiliza o fechamento vertical do outro bloco de dados, que serve para a comparação de normalização orientada e não é o fechamento usado para distinguir os tangles por bracket.

## 3. Reconciliação de incidências e rotações

Para cada estado (`omega1`, endpoint figurado `omega5_fixed_orientation`, endpoint alegado com clasps fixos), o verificador:
1. reconstrói os vizinhos de cada porto a partir das conexões do ledger externo e do fechamento horizontal;
2. lê os vizinhos de cada semiarco nos códigos PD, exigindo que cada rótulo de aresta apareça exatamente duas vezes;
3. encontra a única rotação cíclica que alinha a ordem de portos do ledger à ordem do PD em cada cruzamento;
4. verifica que o par de portos que o PD marca como under corresponde ao segundo par listado em `overstrand_pairs` no ledger importado.

As rotações cíclicas encontradas (convenção: PD posição j corresponde ao porto-fonte j+shift mod 4) são:
- `omega1`: a=1, b=0, c=0, d=3, z0=0, z1=2, z2=0;
- `omega5_fixed_orientation`: a=2, b=3, c=1, d=2, z0=1, z1=2, z2=0;
- `claimed_fixed_clasp_target`: a=1, b=0, c=0, d=3, z0=1, z1=2, z2=0.

Resultado: os três PDs são combinatoriamente compatíveis com as conexões, fechamento horizontal e pares under/over codificados no ledger externo.

## 4. Soma de estados independente

Foi implementada uma segunda contagem de círculos por rastreamento explícito de ciclos no grafo 2-regular suavizado, em vez da contagem por componentes conexas usada pelo verificador anterior. A soma enumera os 128 estados para cada PD.

Resultados reproduzidos:
- inicial: (A^{-15}-A^{-11}+2A^{-7}-A^{-3}+2A-A^5), span 20;
- endpoint com clasps fixos: (A^{-5}+A^{-1}), span 4;
- endpoint figurado: (A^{-9}-A^{-5}+2A^{-1}-A^3+2A^7-A^{11}), span 20, igual a (A^6) vezes o bracket inicial.

## 5. Interpretação e limites

**Demonstrado computacionalmente nesta etapa:** dado o ledger externo, o fechamento horizontal especificado e os três PDs externos, as incidências e rotações cíclicas reconciliam; os pares understrand do PD coincidem com o segundo par do ledger; uma segunda implementação de soma de estados reproduz os brackets.

**Não demonstrado:** que o ledger externo foi lido corretamente da figura original; que a prancha de Carmi–Cohen corresponde aos três PDs; que o mapa de portos é uma reconstrução nossa; ou que o desenho satisfaz a planaridade por uma verificação independente. A CI não deve ser descrita como certificação geométrica da figura.

A compatibilidade interna reduz uma classe de erros de transcrição entre o ledger e os códigos PD, mas não elimina o ponto crítico da objeção: a leitura figura→ledger.

## 6. Próxima etapa — AH.7.458

Retomar a fonte gráfica sem tratar o PD como verdade. Produzir uma folha de evidência local por crossing, documentando quais ramos são visualmente rastreáveis e quais relações over/under podem ser lidas com segurança. Se a figura raster não permitir separar os ramos, registrar indeterminação e buscar o vetor/original editável. A auditoria de consistência desta etapa não autoriza promover a objeção externa a refutação própria.

**Estado epistemológico:** reconciliação externa ledger↔PD e bracket reproduzido por segundo algoritmo; correspondência independente figura↔ledger ainda aberta.


## 7. Execução e correção do verificador

A primeira execução GitHub Actions (`50192203745`) falhou antes de executar os testes porque o script chamado diretamente não encontrava o namespace `scripts` no `sys.path`. O caminho raiz do repositório foi então inserido explicitamente antes da importação do verificador de bracket existente (commit `9ccd5d3e851ad800f3f8cfaec329ae7a9cce76c6`).

A reconciliação e a segunda soma de estados foram executadas em ambiente Python independente durante a auditoria: as rotações e os pares understrand coincidiram nos três estados; os brackets obtidos foram exatamente os três polinômios esperados, com spans 20, 20 e 4 conforme os estados. **A execução GitHub Actions sobre o commit corrigido ainda não apareceu no histórico consultado; portanto, a CI permanece pendente, não aprovada.**


## 8. CI final aprovada

A execução corrigida `50192471435`, no commit `7da1f906e7078f8fb6104aa32fa2926468891596`, concluiu com `success`: verificador e sete testes passaram. A execução anterior `50192363720` identificou um segundo defeito, agora corrigido: o módulo de teste importava o nome de arquivo errado (`verify_g2_l3_external_pd_reconciliation` em vez de `verify_g2_external_pd_reconciliation`). O histórico preserva ambas as falhas e suas correções. A CI aprova a reconciliação computacional, não a leitura independente da figura.
