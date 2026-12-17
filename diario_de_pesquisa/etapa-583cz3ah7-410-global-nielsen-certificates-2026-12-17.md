# Etapa 583-CZ.3-AH.7.410 — verificação global dos certificados Nielsen

**Data:** 17/12/2026  
**Base:** AH.401–AH.409

## Objetivo

Consolidar em uma única verificação as 18 transições dirigidas entre as tuplas candidatas e as tuplas-alvo da família examinada: 16 certificados provenientes da AH.407 e dois certificados residuais da AH.409.

## Verificação independente

Para cada transição, o script:
1. recupera as tuplas fonte e alvo da AH.406;
2. seleciona o caminho explícito certificado pela busca correspondente;
3. reaplica cada movimento Nielsen, na ordem, e exige igualdade exata com a tupla-alvo;
4. inverte a ordem dos movimentos, troca o sinal das multiplicações e reaplica o caminho inverso;
5. exige recuperação exata da tupla fonte.

Assim, cada certificado é validado nos dois sentidos, não apenas pela matriz de abelianização.

## Escopo lógico

A verificação consolida as 18 transições específicas geradas pelo procedimento AH.406. Ela não prova automaticamente que apresentações não examinadas sejam equivalentes, nem substitui uma demonstração geométrica independente de que todas as identificações consideradas representam o mesmo objeto topológico.

## Arquivos

- `scripts/verify_stage583cz3ah7_410_global_nielsen_certificates.py`
- `scripts/tests/test_stage583cz3ah7_410_global_nielsen_certificates.py`
- `.github/workflows/verify-stage583cz3ah7-410.yml`

Resultado numérico e CI aguardando execução.

## Resultado e homologação

Workflow `50067178355` concluído com sucesso.
- Verificador global: aprovado.
- Testes: **2 passed**.
- Transições: 18/18.
- Replay direto: 18/18.
- Replay inverso: 18/18.
- Comprimento máximo de caminho: 6 movimentos.
- Total de movimentos nos 18 certificados: 48.

**Conclusão homologada:** para cada uma das 18 transições específicas, há uma sequência explícita de movimentos Nielsen que leva a tupla candidata à tupla-alvo, e a sequência inversa recupera exatamente a origem. O resultado não estende automaticamente a equivalência a outras apresentações ou identificações topológicas.
