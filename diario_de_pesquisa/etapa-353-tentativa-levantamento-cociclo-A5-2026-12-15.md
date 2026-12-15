# Etapa 353 — Tentativa explícita de levantamento do cociclo de A5 — 15/12/2026

## Objetivo

A Etapa 352 encontrou uma classe não trivial em H1(C3,A5). Nesta etapa fixamos uma representação equivarante concreta K -> A5 e testamos levantamentos explícitos do representante tau^-1.

## Primeiro levantamento

Para a primeira representação certificada, o elemento

`k0 = s1^-1 s4^-1`

mapeia em tau^-1. Sua norma foi calculada no grupo livre de Schreier usando as imagens explícitas de sigma:

`N(k0) = k0 sigma(k0) sigma^2(k0)`

A palavra reduzida tem comprimento 14. Ao aplicar a transformação integral de Smith da Etapa 347, sua parte livre em K_ab tem coordenadas

`(-1, 0, 2, -1, 1, -1)`.

Portanto N(k0) não é a identidade em K, e k0 não é cociclo. Isso não elimina a classe do quociente: elimina apenas esse levantamento curto.

## Levantamento por comutador

Como A5 é perfeito, procuramos um levantamento que esteja em [K,K]. Encontramos

`k1 = [s5,s3] = s5 s3 s5^-1 s3^-1`,

que também mapeia em tau^-1 e tem abelianização nula. Sua norma reduzida tem comprimento 26 e vetor de expoentes nulo. Assim, a obstrução detectada em K_ab desaparece para esse levantamento.

Ainda não sabemos se essa norma é identidade em K. Foi feita uma busca de Van Kampen limitada, usando os oito relatores de Schreier, conjugadores de comprimento no máximo 1 e até três conjugados de relatores. Nenhum certificado foi encontrado. A ausência dentro desses limites é inconclusiva.

## Conclusão

Há agora um candidato explícito em [K,K] que levanta o cociclo não trivial do quociente A5 e cuja norma não é detectada pela abelianização. O problema restante é provar ou refutar

`k1 sigma(k1) sigma^2(k1) = 1` em K.

Se a igualdade for provada, teremos um cociclo de K cuja classe é não trivial porque sua imagem em H1(C3,A5) é não trivial. Se a norma não for identidade, será necessário procurar outro levantamento ou estudar a obstrução no núcleo da representação.

## Certificação

- Script: `scripts/borromean_stage353_A5_cocycle_lift_attempt.py`
- Certificado: `certificados/borromean_stage353_A5_cocycle_lift_attempt.json`
- Entradas: certificados das Etapas 342, 347 e 352.
- Workflow: etapa incluída na CI Python.

**Classificação:** levantamento curto descartado; levantamento por comutador encontrado, mas a condição de cociclo permanece sem decisão. Nenhuma conclusão sobre H1(C3,K) é afirmada.
