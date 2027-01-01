# Exportações de produção — diagramas de Reidemeister

## Fontes e processo

Os SVGs são as fontes vetoriais editáveis:
- `diagramas/reidemeister-I.svg` — TN-V-006.
- `diagramas/reidemeister-I-mirror.svg` — TN-V-009.
- `diagramas/reidemeister-II.svg` — TN-V-007.
- `diagramas/reidemeister-III.svg` — TN-V-008.

O script `scripts/export_reidemeister_production.sh` usa Inkscape para gerar PDF e EPS vetoriais, com texto convertido em caminhos:
- `diagramas/producao/reidemeister-I.pdf` e `.eps`
- `diagramas/producao/reidemeister-I-mirror.pdf` e `.eps`
- `diagramas/producao/reidemeister-II.pdf` e `.eps`
- `diagramas/producao/reidemeister-III.pdf` e `.eps`

Execução local:
```bash
sudo apt-get install inkscape
bash scripts/export_reidemeister_production.sh
```

## CI e entrega

O workflow `.github/workflows/reidemeister-production-exports.yml` instala Inkscape, exporta os oito arquivos, verifica as assinaturas PDF/EPS e os publica como artefato do GitHub Actions por 90 dias. Os binários não são mantidos no histórico Git; os SVGs permanecem como fontes versionadas.

## Execuções homologadas

- Workflow **53176018889**, artefato **18415763112**: exportação dos quatro diagramas, incluindo TN-V-009.
- Workflow **53177387242**, artefato **18417290112**: exportação regenerada após o ajuste das lacunas de RII; oito arquivos PDF/EPS validados.

Os artefatos expiram 90 dias após a geração. A execução mais recente está disponível em:
https://github.com/Gabihenri/teoria-dos-nos/actions/runs/53177387242

## Estado editorial

A exportação técnica não equivale a aprovação editorial. Antes da submissão:
1. revisar matematicamente os quatro SVGs e suas exportações;
2. conferir fontes, espessuras, margens, escala, legibilidade e compatibilidade com a editora;
3. verificar os requisitos específicos de produção da editora escolhida;
4. obter aprovação final do autor.

A exportação preserva vetor. PDF/EPS não substituem as fontes SVG nem a revisão independente.
