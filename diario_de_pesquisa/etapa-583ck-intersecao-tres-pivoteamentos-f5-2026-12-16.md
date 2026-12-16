# Etapa 583-CK — interseção de três cartas de coordenadas livres

**Data:** 16/12/2026  
**Estado:** homologada pela CI 49714095875; artefato conferido.

## 1. Motivação

A Etapa 583-CJ homologou uma terceira redução esparsa exata sobre F5, com a mesma nulidade 96.372. Esta etapa compara os IDs das coordenadas livres das ordens crescente, decrescente e SHA-256, sem inferir estabilidade a partir apenas de contagens agregadas por deslocamento.

## 2. Comparação exploratória dos artefatos homologados

A comparação local dos dois artefatos CI baixados produziu:

| Par de cartas | IDs comuns |
|---|---:|
| Crescente × decrescente | 14.496 |
| Crescente × SHA-256 | 31.434 |
| Decrescente × SHA-256 | 32.343 |
| Interseção tripla | **7.829** |

Dos 7.829 IDs comuns às três estratégias, 4.350 são colunas isoladas no deslocamento (4,4). Restam **3.479 IDs não isolados** comuns às três cartas.

Distribuição preliminar da interseção tripla:
- (0,1): 157; (0,2): 535; (0,3): 36; (0,4): 480.
- (1,0): 155; (1,1): 36; (1,2): 395; (1,3): 17.
- (2,0): 385; (2,1): 86; (2,2): 166; (2,3): 48.
- (3,0): 35; (3,1): 56; (3,2): 96; (3,3): 234.
- (4,0): 289; (4,3): 273; (4,4): 4.350.

## 3. Reprodutibilidade CI

O script `scripts/borromean_stage583ck_comparar_tres_pivoteamentos_f5.py` verifica os hashes dos três arquivos, a identidade das matrizes de origem, as nulidades e as interseções dos IDs. O workflow `.github/workflows/verify-stage583ck.yml` baixa os artefatos homologados das Etapas 583-CH e 583-CJ e publica um certificado.

## 4. Interpretação e limite

A interseção tripla de 7.829 IDs é uma estabilidade observada sob três regras determinísticas específicas. Como 4.350 são colunas isoladas, o subconjunto não isolado comum é 3.479. Mesmo essa persistência não demonstra que tais coordenadas definam um subespaço geométrico canônico: diferentes heurísticas de pivoteamento não esgotam todas as escolhas possíveis.

Não se conclui conjugação não linear nem se identifica uma base canônica do núcleo.

## 5. Homologação

A CI `49714095875` foi aprovada. O artefato `16961475772` foi baixado e seu JSON conferido. As verificações automáticas confirmaram:
- hashes idênticos para os dados de origem, equações e catálogo de colunas;
- 96.372 coordenadas livres em cada uma das três cartas;
- interseções par a par de 14.496, 31.434 e 32.343;
- interseção tripla de 7.829 IDs;
- 4.350 colunas isoladas comuns e 3.479 IDs comuns não isolados.

As contagens exclusivas de cada carta foram 58.271 (crescente), 57.362 (decrescente) e 40.424 (SHA-256). O certificado final está em `certificados/borromean_stage583ck_intersecao_tres_pivoteamentos_f5.json`.

## 6. Conclusão delimitada

A comparação está reproduzida e homologada. Os 3.479 IDs não isolados comuns são candidatos para investigação estrutural posterior, não uma base canônica demonstrada. O próximo passo é testar se esses IDs comuns correspondem a colunas estruturalmente forçadas pelo padrão de incidência da matriz, distinguindo estabilidade por heurística de propriedades independentes da eliminação.
