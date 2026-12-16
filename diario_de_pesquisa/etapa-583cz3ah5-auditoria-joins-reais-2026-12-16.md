# Etapa 583-CZ.3-AH.5 — auditoria do núcleo conjunto em joins reais AG

**Data:** 16/12/2026  
**Estado:** implementação e workflow registrados; execução integral em andamento. Nenhuma aprovação de integração real ou censo global conjunto declarada nesta abertura.

## Objetivo

Submeter o núcleo otimizado `packed_pair_state_census_sorted` a joins reais produzidos pelo enumerador AG, preservando a AG original como linha de base homologada e sem alterar seu código.

## Integração de auditoria

Foi criado `scripts/borromean_stage583cz3ah5_real_join_audit.cpp`, uma cópia de auditoria do enumerador AG com uma chamada adicional ao núcleo AH.4 limitada aos primeiros 1.000 joins reais.

Para cada join auditado:
1. O núcleo AH.4 calcula as 32×32 contagens conjuntas de estados caminho ((s,p)).
2. A rotina AH.2/AH.3 classifica o resultado na tabela 30×2 (bracelete D8 × classe de holonomia).
3. As marginais de palavra são comparadas célula a célula com os 30 totais D8 reconstruídos das 64 células de padrão da AG.
4. As marginais de holonomia são comparadas com as duas classes obtidas pela convolução AG e suas exclusões exatas.
5. Em até 64 joins reais pequenos (produto dos tamanhos das fatias até 4.096), uma enumeração direta independente calcula todas as 60 células e compara com AH.4.

A seleção direta é limitada por tamanho para que a auditoria não transforme um teste inicial em um custo quadrático descontrolado. O número efetivo de verificações diretas será registrado no artefato.

## Reprodutibilidade da entrada

O workflow reutiliza o arquivo arquivado CC e verifica SHA-256:
`819e2bd7e174b803576aa201c905b01dbcd073ad8f4f02fcdd7354744ebfb533`.

Reconstrói a proveniência pré-soma e baixa o arquivo canônico de equações esparsas da execução histórica `49709895701`, conferindo seu SHA-256 já homologado antes da execução.

## Arquivos e commits

- Executável de auditoria: `scripts/borromean_stage583cz3ah5_real_join_audit.cpp`.
- Workflow: `.github/workflows/verify-stage583cz3ah5.yml`.
- Commit do executável: `b8af20f0e4ac745127b6cd88bb904ed6a7d79003`.
- Commit do workflow: `885ae55dddf633e038719ccad05061e7f866da58`.
- Execução Actions: `49782687496` — https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49782687496

No momento do registro, a restauração e verificação do arquivo CC estavam aprovadas e a reconstrução da proveniência pré-soma estava em andamento. Compilação, execução do censo e comparações reais ainda não haviam sido concluídas.

## Critérios para concluir AH.5

- Workflow termina com sucesso.
- Os primeiros 1.000 joins reais passam nas duas reconciliações marginais.
- Cada verificação direta efetivamente executada coincide em todas as 60 células.
- O artefato JSON e seu SHA-256 são preservados.
- A saída confirma que o baseline AG continua reconciliado com os totais homologados.

**Limite:** esta etapa é uma auditoria de equivalência em joins reais amostrados, não o censo conjunto global. Mesmo se aprovada, a tabela palavra–holonomia global continuará pendente até uma execução dedicada que acumule e reconcilie todas as células para todos os joins.

## Resultado final — AH.5 homologada

**Estado:** aprovada em 16/12/2026, após execução integral e inspeção do artefato.

- Workflow: execução `49782687496` — https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49782687496 — conclusão `success`.
- Commit do código auditado: `b8af20f0e4ac745127b6cd88bb904ed6a7d79003`; workflow: `885ae55dddf633e038719ccad05061e7f866da58`.
- Artefato: `borromean-stage583cz3ah5-real-join-audit`, ID `16992458556`; SHA-256 do ZIP: `aaa3cd418bb0adf39e5e99bc933e72668727f647459a32e22e93d1693155334f`.
- SHA-256 do JSON interno: `d7d7d743f347afd5eb834323d6f81689b321b16cf8b99fbca649eedf5b1e224f`.

### Resultado certificado

- 35.294 componentes com caminhos; 188.735.227 caminhos simples de comprimento três; 41.436.748 pares de extremos distintos; 747.421.394 junções candidatas.
- 1.000 joins reais passaram pela reconciliação das 30 marginais D8 e das duas marginais de holonomia.
- 64 joins reais pequenos foram comparados com oráculo direto independente em todas as 60 células da tabela 30×2.
- 10.000 verificações diretas da convolução escalar e 1.000 verificações diretas de padrões foram aprovadas.
- 629.743.355.272 decomposições válidas; 157.435.838.818 ciclos C8; classes `{1,4}` = 98.306.121.241 e `{2,3}` = 59.129.717.577.
- Tempo total: 766.022 ms; pico RSS: 1.156.088 KiB.

A saída confirma o baseline AG e a integração AH.4/AH.3 nos joins reais auditados. **AH.5 não calcula a tabela conjunta global**: os 1.000 joins são uma auditoria amostral, e os 64 oráculos diretos são os casos pequenos elegíveis. A próxima tarefa é medir o custo do núcleo conjunto em amostra ampliada antes de decidir a viabilidade de um censo global AH.6.

A palavra L/R permanece dependente da apresentação e da rotulação da matriz. Nenhuma invariância topológica ou interpretação causal é afirmada.
