# Etapa editorial 039 — teste isolado de compilação da tabela do Capítulo 5

**Data:** 02/01/2027

Foi criado `latex/volume-I/tests/ch05-table-smoke.tex`, que carrega o preâmbulo real do Volume I e inclui o fragmento comparativo de Capítulo 5. O workflow `.github/workflows/latex-volume-I-proof.yml` passa a compilar esse teste separadamente, verificar a existência do PDF e anexá-lo ao artefato.

O teste comprova compilabilidade isolada e integração com os pacotes/tipografia do livro; não comprova adequação visual, que requer inspeção do PDF. A tabela permanece fora de `main.tex` e o gate editorial do Capítulo 5 continua bloqueando sua inclusão.
