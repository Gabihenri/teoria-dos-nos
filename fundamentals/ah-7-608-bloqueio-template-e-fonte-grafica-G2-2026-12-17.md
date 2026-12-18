# AH.7.608 — bloqueio de templates incompletos e auditoria de acesso à fonte

**Data:** 17/12/2026  
**Escopo:** (i) investigar fonte de maior fidelidade para a figura G2; (ii) impedir que o template incompleto seja confundido com certificado.

## 1. Investigação da fonte gráfica

Foi identificada a rota oficial de fonte do arXiv para o identificador e versão do artigo: `https://arxiv.org/e-print/2606.22410v1`. A documentação pública do arXiv explica que submissões podem incluir arquivos TeX e figuras em arquivos separados, e que a submissão-fonte é disponibilizada como pacote compactado quando há múltiplos arquivos.

A tentativa de abrir o endpoint oficial de e-print nesta sessão não foi concluída: a ferramenta de navegação retornou erro de acesso ao URL. Isso **não** demonstra que o pacote não exista, nem que a submissão não contenha uma figura vetorial. Também não foi possível inspecionar o conteúdo do pacote. Portanto:
- existência de pacote de fonte acessível: não confirmada nesta sessão;
- formato original da figura G2 (PDF/EPS/SVG/PNG ou incorporada no TeX): unknown;
- resolução superior à do PDF publicado: unknown;
- dados vetoriais de caminhos e crossings: unknown.

Referências técnicas sobre submissão e figuras do arXiv: documentação oficial de submissão TeX e diferenças de submissão legada.

## 2. Bloqueio fail-closed implementado

Foi criado `scripts/verify_g2_template_readiness.py`. O programa:
- lê o template JSON das duas instâncias R3;
- exige L=3 e escolha explícita do parâmetro de sinal;
- exige seed strand compartilhada e crossings extremos distintos;
- exige exatamente duas instâncias, esquerda e direita, com discos distintos;
- exige dados before/after para os dois R3;
- exige portos, ordem cíclica, caminhos, crossings, over/under, sinais e sistema de rotação;
- exige correspondência de portos e declaração sobre ausência de arcos adicionais;
- exige a remoção R1 correspondente a cada crossing extremo;
- exige que a operação R2 e o estado residual estejam documentados separadamente;
- rejeita o estado atual incompleto.

Quando todos os campos forem preenchidos, o programa retorna apenas `READY_FOR_HUMAN_REVIEW_ONLY`. Isso não é aprovação de R3, prova planar, validação de pixels ou homologação G2.

## 3. Testes adicionados

Foi criado `tests/test_verify_g2_template_readiness.py`, com quatro casos:
1. o template atual, não transcrito, deve ser bloqueado;
2. crossings extremos duplicados devem ser rejeitados;
3. ausência de uma das duas operações locais deve ser rejeitada;
4. parâmetro de sinal não escolhido deve ser rejeitado.

Os arquivos foram publicados no GitHub, mas **os testes não foram executados nesta etapa**. Não há resultado de CI a declarar.

## 4. Limites importantes

O bloqueio verifica completude e consistência interna dos dados fornecidos. Ele não comprova que:
- os portos foram lidos corretamente da figura;
- o desenho representa exatamente três strands e três crossings no disco;
- a ordem cíclica foi transcrita sem erro;
- a isotopia preserva a fronteira;
- a figura fonte não contém arcos adicionais.

Mesmo um template completo deve passar pelos verificadores R3 e de incorporação planar já existentes, além de uma revisão visual independente. A correspondência entre transcrição e fonte precisa de evidência própria.

## 5. Veredito

AH.7.608 melhora a segurança metodológica do fluxo: o template incompleto é bloqueável automaticamente e a busca por fonte vetorial foi documentada sem concluir indevidamente que ela inexiste.

G2 permanece não homologada e não refutada. A principal pendência continua sendo a obtenção de uma representação de maior fidelidade e a transcrição visual independente dos dois discos locais.

## 6. Próxima etapa — AH.7.609

Próximo passo:
- tentar obter o pacote e-print por uma via de acesso compatível com o ambiente, sem contornar controles;
- se houver arquivo de figura separado, inspecionar o objeto original e sua resolução;
- caso a figura esteja incorporada no PDF, avaliar extração do objeto gráfico sem reamostragem;
- manter um log de proveniência do arquivo e hash criptográfico;
- somente então iniciar a marcação dos seis portos por disco, preservando unknown onde a evidência não sustentar uma decisão.
