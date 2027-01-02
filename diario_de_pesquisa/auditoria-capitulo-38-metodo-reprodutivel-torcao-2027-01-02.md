# Auditoria editorial preliminar — Capítulo 38

Data: 02/01/2027.

## Plano e fontes

A matriz editorial reserva o Capítulo 38 para “Método reprodutível para torção de Reidemeister e Whitehead”. Não havia documento numerado 38 em `docs/pesquisa/`. A síntese usa os capítulos 20–22, 29 e 37, o registro AH.7.403 (C7) e AH.7.405–406 (C11).

## Conteúdo criado

- `docs/pesquisa/38-metodo-reprodutivel-torcao-reidemeister-whitehead.md`
- `latex/volume-I/chapters/ch38-reproducible-torsion-method.tex`
- integração em `latex/volume-I/main.tex`
- matriz editorial, índice mestre, índice de pesquisa, navegação MkDocs e verificador editorial atualizados.

## Auditoria científica e ressalvas

O capítulo separa a torção de Reidemeister com coeficientes locais da torção de Whitehead de uma equivalência específica. Explicita entradas obrigatórias, cone, sinais, bases, cancelamentos com pivôs unitários, unidade residual, passagem ao quociente de Whitehead e requisitos de base integral/saturação.

- **C7:** herda AH.7.403. O cone é reduzido por três cancelamentos com pivôs 1; o diferencial residual é (F_3), com inverso integral explícito. A classe (alpha^2eta) e coordenadas (2,1) usam a base integral estabelecida no capítulo 29. O script relata verificação exata local; não se alega CI remota.
- **C11:** herda AH.7.405–406. A unidade residual e sua expressão ciclotômica são registradas. As coordenadas (2,3,4,1) pertencem ao sub-reticulado ciclotômico explicitado; não se afirma que seja a base integral global de (Wh(C_{11})).
- **C15:** resultados, inclusive AH.886, não são extrapolados além do escopo certificado; a torção da colagem topológica original permanece em aberto.
- (SK_1), identificação integral de (K_1), saturação e bases globais precisam ser justificados caso a caso.

## Classificação epistemológica

- **Demonstrado no capítulo:** estrutura lógica do protocolo e distinção entre níveis de cálculo.
- **Herdado:** resultados C7 e C11 dos registros técnicos citados; não são apresentados como resultados novos.
- **Verificado computacionalmente:** identidades exatas reportadas pelos scripts dos casos C7 e C11. Não se reivindica nova execução local ou CI nesta etapa.
- **Condicional:** interpretação em (Wh(C_p)) depende das identificações de (K_1), (SK_1), subgrupo residual e base integral.
- **Em aberto:** base integral global C11, extensão geral e colagem original C15.

## Estado

Capítulo criado e integrado como **TRABALHO EDITORIAL**. Build LaTeX, verificador editorial, Pages e inspeção visual ainda pendentes. A auditoria não é aprovação para submissão.
