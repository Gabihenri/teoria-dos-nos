# AH.7.674 — filtro conservador de obstruções à isotopia relativa à fronteira

**Data:** 21/12/2026  
**Branch:** main

## Pergunta

A planaridade global certificada em AH.673 não demonstra que o patch antigo e o substituto estejam ligados por uma isotopia ambiente que fixe o exterior. AH.674 separa obstruções detectáveis de uma prova positiva de isotopia.

## Implementação

Criados:
- `scripts/audit_relative_isotopy_obstructions.py`
- `scripts/tests/test_audit_relative_isotopy_obstructions.py`

API: `audit_relative_isotopy_obstructions(initial, final)`.

O relatório compara validade das transcrições, ordem cíclica marcada dos portos, orientação nos portos, conectividade orientada entre portos e número de componentes fechadas representadas no modelo. O isomorfismo exato dos dados diagramáticos é reportado separadamente.

## Resultado lógico

Se algum invariante relativo à fronteira diverge, o filtro rejeita a equivalência relativa pretendida sob as convenções do modelo. Se todos coincidem, o resultado é **inconclusivo**. A igualdade dos invariantes não constrói uma isotopia nem fornece uma sequência de movimentos de Reidemeister.

O isomorfismo exato do diagrama não é condição necessária quando se permitem movimentos R1/R2/R3; por isso, não é usado como obstrução à isotopia. É apenas diagnóstico auxiliar.

O campo `conclusive_isotopy_certificate` permanece sempre falso. Nenhum caminho geométrico contínuo foi certificado nesta etapa.

## Testes

- diagrama idêntico: invariantes passam, mas isotopia não é declarada certificada;
- diagramas com diferentes codificações e mesmos dados relativos de fronteira: filtro passa, resultado permanece inconclusivo;
- entrada inválida: rejeição.

## Limites e próximo passo

AH.674 não resolve isotopia ambiente. O passo seguinte deve introduzir um certificado geométrico de movimento: por exemplo, uma isotopia PL explícita em 3D, com exterior fixo, ou uma sequência de patches R1/R2/R3 cujas famílias intermediárias sejam verificadas contra degenerações e colisões. Verificar apenas os estados inicial e final não basta.

**Classificação:** filtro computacional de obstruções necessárias; nenhuma prova positiva de isotopia. G2 permanece sem homologação.

## CI

CI **Verify oriented tangle transcription #86**, execução `50923055996`, job `157196300794`: `Ran 109 tests in 0.023s`, `OK`, conclusão `success`.
