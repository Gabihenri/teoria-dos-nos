# Etapa 406 — estabilidade sob Nielsen elementar — 15/12/2026

## Pergunta

A diferença de grau 4 encontrada nas Etapas 404–405 persiste após uma mudança elementar de geradores livres?

## Busca finita reproduzível

Foram testadas 60 automorfismos de \(F_3\):
- 48 permutações assinadas dos três geradores;
- 12 transvecções elementares à direita \(x_i\mapsto x_i x_j^{\pm1}\), com \(i\ne j\).

Para cada automorfismo, os três relatores candidatos foram transportados palavra a palavra; o ideal bilateral truncado até grau 4 foi recalculado sobre os inteiros. A comparação foi feita tanto sobre os espaços racionais quanto sobre as formas normais integrais de Hermite.

## Resultado

Foi encontrada exatamente uma transformação na família testada que alinha os espaços racionais e os reticulados integrais:

\[
\boxed{x_1\mapsto x_1,\qquad x_2\mapsto x_2,\qquad x_3\mapsto x_3^{-1}.}
\]

Para essa transformação:
- posto do reticulado semissimplicial: 14;
- posto do reticulado candidato transformado: 14;
- espaços racionais coincidentes;
- formas normais de Hermite integrais coincidentes.

Logo, **os ideais bilaterais integrais truncados até grau 4 coincidem após inverter o terceiro gerador candidato**. A diferença sob a marcação literal anterior não é estável nem mesmo sob essa simples mudança de orientação.

## Interpretação

A Etapa 404 detectou uma diferença genuína sob a identificação marcada original. A Etapa 406 mostra que essa diferença é removida pela automorfismo livre que inverte \(x_3\). Portanto, não se pode tratá-la como obstrução intrínseca sem antes resolver corretamente a marcação/periferia dos meridianos.

O resultado não prova isomorfismo dos grupos completos, nem igualdade dos fechos normais completos. Também não é uma classificação sob todo \(\operatorname{Aut}(F_3)\): foram testadas apenas 60 transformações de comprimento elementar, sem composições gerais nem automorfismos IA arbitrários.

A coincidência refere-se especificamente ao quociente da álgebra integral de Magnus truncada até grau 4, sob a transformação exibida. Não a identificamos automaticamente com igualdade dos quocientes nilpotentes de classe 4.

## Arquivos

- Script: `scripts/borromean_stage406_bounded_nielsen_test.py`.
- Certificado: `certificados/borromean_stage406_bounded_nielsen_test.json`.
- Workflow: `.github/workflows/borromean-stage406.yml`.
- CI: [49518150629](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49518150629), conclusão `success`.

**Classificação:** igualdade integral exata dos ideais bilaterais de Magnus truncados até grau 4 após uma inversão elementar de gerador; não é prova de isomorfismo dos grupos originais.
