# Auditoria e conversão LaTeX — Capítulo 26: índice das unidades ciclotômicas

Data: 02/01/2027  
Fonte primária localizada pelo índice: `docs/pesquisa/26-indice-unidades-ciclotomicas.md`  
Arquivo LaTeX: `latex/volume-I/chapters/ch26-cyclotomic-unit-index-c7.tex`

## Localização e proveniência

O caminho da fonte não foi presumido: foi obtido da entrada “Índice e base fundamental de unidades” no índice efetivo `docs/pesquisa/index.md`. O conteúdo integral da fonte foi então consultado. A conversão preserva a cadeia de dependência matemática e explicita a entrada teórica externa.

## Auditoria matemática

1. O campo é (K^+=\mathbb Q(\zeta_7+\zeta_7^{-1})), de grau 3, com polinômio mínimo (f(x)=x^3+x^2-2x-1), discriminante 49 e anel de inteiros (\mathbb Z[\alpha]).
2. A ação (\sigma(\zeta_7)=\zeta_7^2) permuta ciclicamente (\alpha,\beta,\gamma).
3. De (f(\alpha)=0), obtém-se (\gamma=-\alpha^2-\alpha+1), enquanto (\beta=\alpha^2-2).
4. A Tabela B.4 de Cohen lista, para o campo cúbico real de discriminante 49 e polinômio indicado, o par fundamental ((\varepsilon_1,\varepsilon_2)=(-\gamma,-\beta)), nas coordenadas da base integral ((1,\alpha,\alpha^2)).
5. Aplicar (\sigma^2) produz ((-\beta,-\alpha)). Como automorfismos preservam o grupo de unidades e levam sistemas fundamentais a sistemas fundamentais, conclui-se (\mathcal O_{K^+}^{\times}=\langle-1,\alpha,\beta\rangle) e índice 1.
6. O verificador confirma as identidades algébricas e a ação de Galois, mas não prova a fundamentalidade do par de Cohen. Essa dependência é mantida explicitamente no capítulo.
7. O regulador decimal é consistência numérica; não é prova do índice.
8. A conclusão não fornece coordenadas de torção de Whitehead nem uma identificação integral automática com (\operatorname{Wh}(C_7)).

## Ajustes editoriais

- Conversão para inglês acadêmico de trabalho.
- Separação entre teorema importado, identidades algébricas verificáveis e conclusões.
- Citação BibTeX existente `Cohen1993`, sem duplicar entrada bibliográfica.
- Integração no mestre como capítulo de trabalho, sem declarar liberação editorial.
- Capítulos 2 e 11: caminhos e comandos longos reformatados com pontos reais de quebra; a eficácia será avaliada pelo log da nova CI, não presumida.

## Estado

**CONVERSÃO INTEGRADA — PROVA/CI PENDENTE.**  
A auditoria é de consistência matemática e proveniência; não substitui revisão bibliográfica independente da tabela de Cohen, inspeção do PDF, nem auditoria global do Volume I.

Ressalvas preservadas: AH.854 não homologada; identificação original C15 e (Wh(C_{15})) permanecem em aberto; este capítulo não resolve torção de Whitehead de equivalência celular específica; manuscrito não submetido.
