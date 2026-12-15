# Etapa 583-A — auditoria de automorfismos livres por dobramentos de Stallings

**Data:** 15/12/2026  
**Repositório:** \`Gabihenri/teoria-dos-nos\`, branch \`main\`  
**CI:** execução [49642903414](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49642903414), concluída com sucesso.  
**Artefato:** \`borromean-stage583a-stallings-basis-audit\`.

## Pergunta

Entre os 19.160 mapas candidatos preservados pelo filtro da Etapa 582, quais definem automorfismos do grupo livre \(F_3=\langle x_1,x_2,x_3\rangle\)?

Para cada padrão de sinais \((\varepsilon_1,\varepsilon_2,\varepsilon_3)\) e tripla de conjugadores \((c_1,c_2,c_3)\), o mapa testado é

\[
\phi(x_i)=c_i\,x_{i+1}^{\varepsilon_i}\,c_i^{-1},
\]

com índices cíclicos \(1\to2\to3\to1\).

## Método certificado

Para cada candidato, construiu-se o bouquet baseado das três palavras-imagem e aplicaram-se dobramentos de Stallings até obter o grafo núcleo determinístico. O critério de sobrejetividade é que o grafo dobrado seja a rosa de posto três: um vértice e exatamente três laços positivos, rotulados \(1,2,3\).

Quando esse critério é satisfeito, as imagens geram \(F_3\); portanto \(\phi\) é sobrejetiva. Como \(F_3\) é finitamente gerado e hopfiano, \(\phi\) é também injetiva e, assim, um automorfismo.

O verificador contém controles positivos (identidade e uma transformação de Nielsen) e negativos (imagem \(x_1\mapsto x_1^2\) e imagens duplicadas). O arquivo de entrada é vinculado ao certificado por SHA-256.

## Resultado

| Padrão de sinais | Candidatos | Automorfismos de \(F_3\) | Não sobrejetivos |
|---|---:|---:|---:|
| \((+,-,-)\) | 6.406 | 1.184 | 5.222 |
| \((-,+,-)\) | 6.348 | 1.258 | 5.090 |
| \((-,-,+)\) | 6.406 | 1.184 | 5.222 |
| **Total** | **19.160** | **3.626** | **15.534** |

A auditoria classifica 3.626 mapas como automorfismos de \(F_3\) e 15.534 como endomorfismos não sobrejetivos. O certificado preserva os índices exatos dos candidatos em cada classe e a distribuição das formas dos grafos dobrados.

## Interpretação e limites

Este resultado é uma classificação no grupo livre, não no grupo do enlace de Borromeu. Em particular:

- ser automorfismo de \(F_3\) não prova que o mapa preserva o fecho normal dos relatores de Borromeu;
- não ser automorfismo de \(F_3\), isoladamente, não exclui que um endomorfismo induza um automorfismo no quociente apresentado;
- o teste não estabelece preservação dos subgrupos periféricos, equivalência de enlaces ou homeomorfismo dos complementos.

Assim, os 3.626 mapas são uma subfamília estruturalmente identificada para estudo de levantamentos por automorfismos livres; os outros 15.534 permanecem relevantes para a pergunta mais ampla sobre mapas induzidos no quociente.

## Reprodutibilidade

- Verificador: \`scripts/borromean_stage583a_stallings_basis_audit.py\`.
- Workflow: \`.github/workflows/borromean-stage583a-stallings-basis-audit.yml\`.
- Workflow corrigido: \`.github/workflows/borromean-stage583a-stallings-basis-audit-v2.yml\`.
- Entrada: artefato integral da Etapa 582, execução \`49638601743\`.
- SHA-256 do JSON de entrada: \`b125779eaaebf758881974df87160bf6ad3e8e1f6dee945f04b9119afc9675a8\`.
- Certificado CI: artefato \`16928437579\`, digest \`sha256:eae3f255c99f30b9ba49824898f282a12a316728338add50c3cfc7a5b1fae087\`.

## Próximo passo

Prosseguir com a Etapa 583: testar a preservação dos relatores e a descida ao grupo apresentado. A classificação de automorfismos de \(F_3\) pode ser usada como uma trilha estrutural paralela, sem descartar automaticamente os endomorfismos não sobrejetivos no quociente.
