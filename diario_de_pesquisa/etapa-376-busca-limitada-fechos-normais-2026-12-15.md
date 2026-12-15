# Etapa 376 — Busca limitada de igualdade dos fechos normais — 15/12/2026

## Objetivo

Investigar se os relatores da apresentação de fecho da trança da Etapa 373 e os relatores de Wirtinger da Etapa 329 geram o mesmo subgrupo normal de F(m1,m2,m3), sem confundir falha de conjugação relator-a-relator com desigualdade de grupos.

## Procedimento reprodutível

O novo verificador `scripts/borromean_stage376_bounded_normal_closure_search.py` lê diretamente os certificados das Etapas 329 e 373 e testa as duas inclusões:

1. cada relator candidato como produto de no máximo dois conjugados de relatores de Wirtinger ou inversos;
2. cada relator de Wirtinger como produto de no máximo dois conjugados de relatores candidatos ou inversos.

Em cada fator, o conjugador é uma palavra de comprimento no máximo 1 nos três geradores. A igualdade é testada exatamente no grupo livre, após redução livre; rotações cíclicas do alvo são admitidas porque correspondem a conjugação global. O espaço contém 42 fatores conjugados distintos potenciais e 1.764 produtos ordenados de dois fatores por direção.

## Interpretação lógica

- Se ambas as inclusões forem certificadas para todos os relatores, então os fechos normais são iguais e as apresentações definem o mesmo grupo sob a identificação direta.
- Se alguma busca falhar, o resultado é inconclusivo: identidades com mais fatores, conjugadores maiores ou mudança de Nielsen ainda podem existir.
- O teste não é um algoritmo geral de decisão de igualdade de subgrupos normais.

## Relação com a Etapa 375

A ausência de conjugação cíclica direta na Etapa 375 permanece correta. A etapa atual testa um mecanismo mais amplo, mas ainda finito. Não se transporta a ação C3 nem se conclui equivalência periférica nesta etapa.

## Reprodutibilidade e CI

- Script: `scripts/borromean_stage376_bounded_normal_closure_search.py`
- Workflow: `.github/workflows/borromean-stage376.yml`
- Entradas: certificados versionados das Etapas 329 e 373.
- A CI verifica a execução e as dimensões exatas da busca em ambas as direções.

**Classificação:** busca exata limitada. Qualquer resultado negativo será registrado apenas como ausência de testemunha dentro dos limites declarados; igualdade ou desigualdade dos fechos normais continua em aberto até prova explícita.

## Próxima etapa

Se a busca limitada não fechar as duas inclusões, ampliar sistematicamente a procura por transformações de Nielsen/Andrews–Curtis e identidades de Van Kampen. Só após obter uma isomorfia marcada será legítimo transportar C3 e comparar classes externas, meridianos e longitude.

## Resultado computado e identidade positiva parcial

A CI executou a busca nas duas direções. Foram considerados 42 conjugados elementares e 1.764 produtos ordenados de dois fatores por direção.

Foi encontrado um testemunho positivo: o relator de Wirtinger R3 é conjugado ciclicamente ao produto

(m3 r2 m3^-1)(m2^-1 r1 m2),

onde r1,r2 são relatores da apresentação de fecho da trança. Logo, R3 pertence ao fecho normal dos relatores candidatos. O certificado registra os conjugadores e os sinais de cada fator.

Não foram encontrados, dentro do mesmo limite, testemunhos para R1,R2 nem para qualquer dos três relatores candidatos como produto de até dois conjugados de relatores de Wirtinger. Assim, obtivemos uma inclusão parcial em apenas uma direção, não a igualdade dos fechos normais. Tampouco provamos que sejam diferentes.

Certificado: certificados/borromean_stage376_bounded_normal_closure_search.json.
