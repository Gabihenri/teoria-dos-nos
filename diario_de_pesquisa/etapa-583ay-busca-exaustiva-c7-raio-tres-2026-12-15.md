# Etapa 583-AY — busca exaustiva de sete células com conjugadores de raio três

**Data:** 15/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`, branch `main`  
**HEAD de código usado pelos jobs:** `0973ca04d1433e875be296269f8d0b76f1f22959`  
**Execução do workflow:** [49673458490](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49673458490)  
**Commit do evento que iniciou o workflow:** `fa1620586e34b92ba4c2463f0338e67081fb8af9`

## Objetivo

Decidir, para os três alvos previamente fixados no estudo, se existe uma decomposição em sete fatores/células no domínio finito correspondente a conjugadores de raio no máximo três. A busca percorre todos os primeiros fatores (c\in C) e todos os elementos (p\in D_2), usando a decomposição implementada no verificador da etapa.

## Domínio e cobertura

- (|C|=1.123).
- (|D_2|=1.258.837).
- Comprimento máximo de célula: 16; comprimento máximo de palavra em (D_2): 32.
- 3 alvos, 16 shards por alvo, 48 shards no total.
- Para cada alvo: (1.123\times1.258.837=1.413.673.951) consultas.
- Total: (3\times1.413.673.951=4.241.021.853) consultas.

O agregador reuniu 48 certificados de shard. A execução teve 49 jobs: 48 buscas e um agregador; todos concluíram com sucesso. O agregador validou a cobertura completa dos intervalos de (p), sem lacunas ou sobreposições, e produziu o certificado final.

## Resultados

| Alvo | Valores de (p) exauridos | Consultas em (c) | Pares candidatos | Acertos |
|---|---:|---:|---:|---:|
| 0 | 1.258.837 | 1.413.673.951 | 15.592.192 | 0 |
| 1 | 1.258.837 | 1.413.673.951 | 15.592.192 | 0 |
| 2 | 1.258.837 | 1.413.673.951 | 15.592.192 | 0 |
| **Total** | **3.776.511** | **4.241.021.853** | **46.776.576** | **0** |

Nenhum testemunho foi encontrado para qualquer dos três alvos.

## Certificado e auditoria

- Artefato agregado: `borromean-stage583ay-full-c7-search`, ID `16943399481`.
- SHA-256 do ZIP publicado pelo GitHub: `ca0aea85fd3d9f6cb1d9a9d41c8e09baf7c94825f24919b22a5dd4b18e18d302`.
- O ZIP foi baixado e o JSON interno `borromean_stage583ay_full_c7_search.json` foi lido.
- O certificado declara 48 shards, cobertura integral de (p\in D_2) e de todos os primeiros fatores (c\in C), 1.413.673.951 consultas por alvo e zero acertos.
- Run concluído com `success`; job agregador `153014413892` concluiu com `success`, incluindo download dos certificados, agregação da cobertura e upload do certificado final.
- Os jobs fizeram checkout do `main` corrigido (`0973ca04...`); o SHA do evento que iniciou o workflow é registrado separadamente acima.

## Conclusão estritamente delimitada

Para cada um dos três alvos, **não existe decomposição em (C^7) dentro do domínio exaustivamente pesquisado**, isto é, com a família (C) e os conjugadores de raio no máximo três definidos neste estudo.

Isso **não** prova que os alvos estejam fora do fecho normal completo dos relatores. Também não decide decomposições com oito ou mais células, nem buscas que permitam conjugadores de raio maior que três. A conclusão não deve ser ampliada além do domínio certificado.

## Próxima questão

Manter separadas duas perguntas: (1) se há uma obstrução matemática independente que exclua os alvos do fecho normal completo; e (2) como ampliar o domínio de conjugadores/células sem perder exatidão e sem extrapolar os resultados finitos atuais.
