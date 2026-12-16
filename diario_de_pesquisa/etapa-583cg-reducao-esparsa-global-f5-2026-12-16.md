# Etapa 583-CG — redução esparsa global exata sobre F5

**Data:** 16/12/2026  
**Estado:** homologada pela CI 49712868312; as duas reduções globais independentes foram reproduzidas no GitHub Actions, com artefato de certificado publicado e baixado para conferência.

## 1. Entrada validada

A redução usa exclusivamente o artefato da Etapa 583-CC, homologado na CI `49709895701` e auditado independentemente na Etapa 583-CD. O hash SHA-256 do JSONL gzip é `ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215`; o hash descompactado é `eb071d35f21214b5fc0200b352e4b5636526091db13acf12854640e9fc6c3eb2`.

Dimensões da matriz: 1.629.156 linhas, 791.676 colunas e 2.984.225 coeficientes não nulos. Foram retiradas apenas da estrutura ativa as 602.382 linhas que já eram zero com RHS zero; as 4.350 colunas isoladas foram mantidas na contagem global de variáveis.

## 2. Método

Foi executada eliminação gaussiana esparsa exata em \\(\\mathbb F_5\\), com escolha dinâmica de coluna de menor grau ativo e linha pivô de menor peso. A execução completa foi repetida com desempates determinísticos opostos (ordem crescente e decrescente de coluna/linha). As sequências de pivôs são diferentes, mas os resultados invariantes coincidem.

## 3. Resultado global

| Indicador | Resultado |
|---|---:|
| Posto global | **695.304** |
| Nulidade global | **96.372** |
| Linhas dependentes reduzidas a zero | 331.470 |
| Linhas contraditórias | **0** |
| Colunas ativas livres | 92.022 |
| Colunas isoladas | 4.350 |
| Pico de coeficientes ativos | 2.984.225 |
| Crescimento de fill-in | 0 |

A identidade posto + nulidade = 791.676 foi verificada. As duas reduções produziram 695.304 pivôs e nenhuma linha residual (0=b\ne0). Assim, o sistema linear global exportado é consistente sobre \\(\\mathbb F_5\\), com nulidade exata 96.372.

Hashes das sequências de pivôs:
- Crescente: `f1a4daa8a0c1a3fe02b41ffe9d35f63d17f08f4e0db51179164e92d30e100d55`.
- Decrescente: `d9375d0eeb99ffc646c916dc71a739f516ac4bfcdfa56b86ca86eeea18dd612a`.

## 4. Limites científicos

O resultado é exato para a matriz linearizada exportada na Etapa 583-CC, sobre o campo finito F5. Não demonstra conjugação não linear das representações, não prova que uma solução linearizada se levante a uma solução não linear e não autoriza extrapolação automática para outros campos ou para característica zero.

## 5. Reprodutibilidade

- Script: `scripts/borromean_stage583cg_reducao_esparsa_global_f5.py`.
- Certificado local: `certificados/borromean_stage583cg_reducao_global_f5.json`.
- Workflow: `.github/workflows/verify-stage583cg.yml`.
- A CI foi configurada para baixar o artefato homologado da Etapa 583-CC, repetir as duas reduções e publicar o certificado de execução.

## 6. Próxima etapa

Aguardar a CI reproduzir os dois resultados. Depois, auditar o certificado de posto/nulidade e investigar a interpretação matemática da família de soluções lineares, sem confundi-la com conjugação não linear.
