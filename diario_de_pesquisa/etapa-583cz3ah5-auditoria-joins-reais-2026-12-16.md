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
