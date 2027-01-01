# Exportações de produção — diagramas de Reidemeister

## Fontes e processo

Os SVGs são as fontes vetoriais editáveis:
- diagramas/reidemeister-I.svg
- diagramas/reidemeister-II.svg
- diagramas/reidemeister-III.svg

O script scripts/export_reidemeister_production.sh usa Inkscape para gerar PDF e EPS vetoriais, com texto convertido em caminhos:
- diagramas/producao/reidemeister-I.pdf e .eps
- diagramas/producao/reidemeister-II.pdf e .eps
- diagramas/producao/reidemeister-III.pdf e .eps

Execução local:
```bash
sudo apt-get install inkscape
bash scripts/export_reidemeister_production.sh
```

## CI e entrega

O workflow .github/workflows/reidemeister-production-exports.yml instala Inkscape, exporta os seis arquivos, verifica assinaturas PDF/EPS e os publica como artefato do GitHub Actions por 90 dias. Os binários não são mantidos no histórico Git para evitar commits de arquivos gerados; o SVG permanece a fonte versionada.

## Estado editorial

A exportação técnica não equivale a aprovação editorial. Antes da submissão:
1. revisar matematicamente os três SVGs e as seis exportações;
2. conferir fontes, espessuras, margens, escala, legibilidade e compatibilidade com a editora;
3. verificar os requisitos específicos de produção da editora escolhida;
4. obter aprovação final do autor.

A exportação preserva vetor. O PDF/EPS não substitui a fonte SVG nem a revisão independente.
