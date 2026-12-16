# Etapa 583-CI — sensibilidade das coordenadas livres à ordem de pivoteamento

**Data:** 16/12/2026  
**Estado:** homologada pela CI 49713668059; certificado publicado e conferido.

## 1. Pergunta

A Etapa 583-CH identificou 96.372 coordenadas livres em cada uma de duas reduções esparsas exatas, com ordens opostas de desempate. A dimensão do núcleo é invariante, mas a seleção de coordenadas livres pode depender do pivoteamento. Esta etapa quantifica essa dependência por comparação dos IDs globais.

## 2. Resultado

| Comparação | Quantidade |
|---|---:|
| Livres na ordem crescente | 96.372 |
| Livres na ordem decrescente | 96.372 |
| IDs livres em ambas | **14.496** |
| Exclusivos da ordem crescente | 81.876 |
| Exclusivos da ordem decrescente | 81.876 |
| Diferença simétrica | 163.752 |

A interseção contém 4.350 colunas isoladas, todas do deslocamento (4,4). Portanto, há 10.146 IDs livres em ambas as ordens que não são colunas isoladas.

## 3. Distribuição por deslocamento da interseção

| Deslocamento | IDs comuns |
|---|---:|
| (0,1) | 548 |
| (0,2) | 2.072 |
| (0,3) | 130 |
| (0,4) | 959 |
| (1,0) | 1.021 |
| (1,1) | 97 |
| (1,2) | 1.677 |
| (1,3) | 43 |
| (2,0) | 993 |
| (2,1) | 262 |
| (2,2) | 400 |
| (2,3) | 100 |
| (3,0) | 106 |
| (3,1) | 158 |
| (3,2) | 213 |
| (3,3) | 290 |
| (4,0) | 509 |
| (4,3) | 568 |
| (4,4) | 4.350 |

Os deslocamentos não listados têm zero IDs na interseção.

## 4. Interpretação

As duas heurísticas produzem cartas de coordenadas distintas para o mesmo espaço de soluções de dimensão 96.372. O conjunto comum de 14.496 IDs é apenas a interseção de duas escolhas algorítmicas; não é, sem prova adicional, um subespaço geométrico canônico nem uma base invariável do núcleo.

As 4.350 colunas de deslocamento (4,4) são estruturalmente isoladas no sistema esparso, logo representam variáveis genuinamente não restringidas pelas equações exportadas. As outras 10.146 coordenadas comuns exigem investigação adicional: sua permanência como livres em duas ordens não prova que sejam isoladas ou invariantes sob toda estratégia de pivoteamento.

## 5. Reprodutibilidade

- Script: `scripts/borromean_stage583ci_auditar_sensibilidade_pivoteamento_f5.py`.
- Certificado: `certificados/borromean_stage583ci_sensibilidade_pivoteamento_f5.json`.
- Workflow: `.github/workflows/verify-stage583ci.yml`.
- CI: run `49713668059`, artefato `16960162565`.
- Entradas: equações 583-CC e classificação homologada 583-CH.

## 6. Limites e próxima etapa

O resultado não constrói uma base canônica do núcleo nem prova conjugação não linear. A etapa seguinte deverá distinguir variáveis estruturalmente isoladas, coordenadas livres persistentes sob heurísticas adicionais e coordenadas livres dependentes da ordem. Um teste adicional útil é alterar a regra de desempate sem alterar o sistema, mantendo o mesmo controle de exatidão e reprodutibilidade.
