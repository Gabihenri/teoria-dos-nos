# Revalidação LaTeX após correções de proveniência — 02/01/2027

Solicita-se nova compilação do documento mestre pelo workflow existente, sem alteração de sua configuração, para validar o HEAD após as correções de quebra de caminhos de proveniência nos capítulos 30–34.

## Base de comparação

- Prova anterior: run `53259881205`, artefato `18450845666`, commit `186f2df914a4694fcb6e64d7439fc6b594926bd0`, 213 páginas.
- Correções de fonte posteriores: `ca787262` (cap. 30), `837a85a2` (cap. 31), `aa2a2f42` (cap. 32), `75937c21` e `1f84af06` (cap. 33/34), com registro consolidado em `cd46d748`.
- A prova anterior ainda continha overfulls de 298,28241 pt (cap. 30), 195,4948 pt (cap. 31), 111,42386 pt (cap. 32), 201,2939 pt e 186,49155 pt (cap. 33), e 179,80464 pt (cap. 34). Os valores posteriores devem ser medidos, não presumidos.

## Verificações obrigatórias

1. Confirmar status do build, commit efetivamente compilado e artefato.
2. Comparar os avisos de referências cruzadas e citações; inspecionar `.bbl` e `.blg`.
3. Registrar os overfulls atuais por capítulo, arquivo e linha, incluindo o aviso pequeno de 1,30823 pt observado no capítulo 41.
4. Confirmar a tabela `tabularx` do capítulo 40 e reinspecionar visualmente os capítulos 38–43 no PDF novo, dando atenção às alterações posteriores nos capítulos 39, 41 e 43.
5. Não interpretar sucesso técnico como revisão matemática, bibliográfica, linguística ou acessibilidade PDF/UA.

O build anterior processou 19 itens bibliográficos; as chaves `Milnor1971`, `Quillen1973`, `Neukirch1999`, `Cohen1993` e `DavisKirk2001` apareceram no `.bbl`, sem avisos de referências/citações indefinidas no `main.log`. A nova execução deve reconfirmar isso no HEAD atual.

Ressalvas invariantes: C15 e `Wh(C15)` da colagem original permanecem em aberto; AH.854 não está homologada como auditoria completa; AH.886 tem homologação de escopo estrito; o Volume I não foi submetido; PDF/UA permanece pendente.
