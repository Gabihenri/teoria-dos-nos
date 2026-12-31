# Auditoria de continuidade AH.7.431 — colagem ciclotômica e estado C15

**Data:** 31/12/2026  
**Branch auditada:** `main`  
**Escopo:** AH.7.427–433, quadrados de Milnor de C15, índices editoriais e publicação pública.  
**Natureza:** auditoria de consistência e reconciliação documental; não é nova demonstração nem homologação matemática.

## 1. Resultado executivo

A sequência tem duas entradas AH.7.427 e duas AH.7.428 com escopos distintos. Também existem AH.7.429 (índice de unidades) e AH.7.429 (módulo de fronteira). Os códigos AH.7.427–434 são reutilizados por arquivos de outra frente de 17/12/2026 no mesmo repositório. A identificação inequívoca deve sempre usar título, data e caminho completo, não apenas o código.

A auditoria aritmética detectou erro material na correção AH.7.428 e, por consequência, em AH.7.430–431. Em
\[
\mathbb F_{81}=\mathbb F_3[x]/(\Phi_5(x)),\quad y=1+x,
\quad \eta_a=\frac{2-x^a-x^{-a}}{2-x-x^{-1}},
\]
as reduções corretas são
\[
\boxed{\eta_2=\eta_7=y^{10}=1+2x^2+2x^3,\qquad \eta_4=1.}
\]
A igualdade \(\eta_4=1\) decorre também de \(4\equiv-1\pmod5\). Portanto as três unidades geram \(\langle y^{10}\rangle\cong C_4\), e não \(\langle y^5\rangle\cong C_8\). O registro AH.7.427 de “reduções das unidades reais ciclotômicas” contém os valores corretos; a correção AH.7.428 posterior está errada.

O pareamento de todo \(\mu_{30}\) com \(\mu_6\) em \(\mathbb F_{25}\), registrado em AH.7.431, é correto. Mas, com as reduções corrigidas, a imagem gerada somente pelas unidades circulares reais compatíveis e por \(\mu_{30}\) tem ordem **40**, não 80. A AH.7.431 não pode ser homologada na redação atual.

A inclusão inferior de ordem 80 para a imagem total de \(\Delta\) continua válida por unidades explícitas da colagem externa: \(1+t\mapsto(2,y)\) e \(-1\mapsto(2,-1)\) geram \(\mathbb F_3^\times\times\langle y\rangle\). A inclusão superior de AH.7.428 depende da classificação completa das unidades compatíveis. A prova escrita indica a estratégia correta, mas as reduções das razões de Sinnott provenientes do divisor 5 não estão documentadas com detalhe suficiente para fechar a auditoria (há casos em que numerador e denominador reduzem ambos a zero e a razão precisa ser simplificada antes da redução). Até completar esse ponto, o resultado seguro é
\[
|\operatorname{im}\Delta|\ge80,\qquad
|\operatorname{im}\partial|\mid2.
\]
Logo a fronteira tem ordem 1 ou 2; a igualdade 2 permanece condicional.

## 2. Reconstrução dos arquivos efetivos

| Código | Arquivo | Resultado da auditoria |
|---|---|---|
| AH.7.427 | `etapa-583cz3ah7-427-reducoes-unidades-reais-ciclotomicas-c15.md` | Valores \(y^{10},1,y^{10}\) corretos; imagem da família de ordem 4. |
| AH.7.427 | `etapa-583cz3ah7-427-reducao-raizes-unidade-colagem-c15-2026-12-31.md` | \(y^{32}=x\) e compatibilidade de \(\mu_{30}\) corretos; não determina a imagem total. |
| AH.7.428 | `etapa-583cz3ah7-428-correcao-reducoes-ciclotomicas-c15.md` | **Corrigida pela auditoria:** valores \(y^{35},y^{25},y^{35}\) incorretos. |
| AH.7.428 | `etapa-583cz3ah7-428-imagem-completa-fronteira-c15-2026-12-31.md` | Inclusão inferior de ordem 80 explícita; inclusão superior exige certificado completo das reduções de todos os geradores. |
| AH.7.429 | `etapa-583cz3ah7-429-numero-classes-e-indice-unidades-ciclotomicas-c15.md` | \(h(K^+)=1\) e índice de Sinnott 1 para o grupo real completo; não prova que apenas três \(\eta\) gerem. |
| AH.7.429 | `etapa-583cz3ah7-429-representante-fronteira-k0-c15-2026-12-31.md` | \(P_{(1,1-x)}\) representa o coset não trivial se a fronteira externa tiver ordem 2; conclusão condicional à inclusão superior. |
| AH.7.430 | `etapa-583cz3ah7-430-geradores-sinnott-e-colagem-c15.md` | Compatibilidade exige expoente par de \(u_5\); imagem real compatível de ordem 16 corrigida para 8. |
| AH.7.431 | `etapa-583cz3ah7-431-compatibilidade-mu30-imagem-residual-c15-2026-12-31.md` | Pareamento de \(\mu_{30}\) correto; conclusão de imagem combinada de ordem 80 corrigida para 40. |
| AH.7.432 | `etapa-583cz3ah7-432-nao-trivialidade-infinitude-whitehead-c15-2026-12-31.md` | Determinante + Higman é argumento válido para não trivialidade e ordem infinita da classe de \(F\), independente da fronteira; requer que \(F\) seja de fato a torção do mapa candidato conforme AH.7.405. |
| AH.7.433 | `etapa-583cz3ah7-433-posto-e-suporte-ciclotomico-whitehead-c15-2026-12-31.md` | Posto 4 e avaliações nas componentes 3 e 5 corretos; “coordenada zero na direção de condutor 5” é excessivo sem decomposição integral certificada. |

Os registros históricos são preservados; as correções devem ser anexadas, não sobrescritas.

## 3. Recontagem exata das imagens em C0

Em \(C_0^\times\cong C_2\times C_{40}\), escreva a segunda coordenada como \(y^j\):
- \(u_5\) tem imagem \(y^{15}\); compatibilidade força expoente par, logo a contribuição mínima é \(y^{30}\);
- \(\eta_2,\eta_7\) reduzem a \(y^{10}\), e \(\eta_4\) a 1;
- \(\mu_{30}\) fornece \((1,y^{32})\) e \((-1,y^{20})\).

Os expoentes \(30,10,32,20\) geram \(\langle y^2\rangle\) de ordem 20; com a primeira coordenada, a imagem desse subgrupo tem ordem 40. Portanto AH.7.431, que atribui ordem 80 a essa soma, usa indevidamente o expoente \(5\) proveniente da correção errada AH.7.428.

Separadamente, \(1+t\mapsto(2,y)\) e \(-1\mapsto(2,-1)\) produzem \((1,y^{21})\) e \((2,1)\); como \(\gcd(21,40)=1\), geram todo \(\mathbb F_3^\times\times\langle y\rangle\), de ordem 80. Essa é uma inclusão inferior para \(\operatorname{im}\Delta\), não uma prova da inclusão superior.

## 4. Fronteira e objetos que não devem ser confundidos

O quadrado externo é \(R=A\times_{C_0}B\), com \(|K_1(C_0)|=160\). A exatidão fornece \(\ker\partial=\operatorname{im}\Delta\). Com a inclusão inferior de ordem 80, a ordem da imagem da fronteira divide 2. Para concluir que é exatamente 2, é preciso provar \(\operatorname{im}\Delta\subseteq\mathbb F_3^\times\times\langle y\rangle\) para todos os elementos de \(K_1(A)\) e \(K_1(B)\), incluindo todas as reduções dos geradores de Sinnott.

A classe \([P_{(1,1-x)}]-[R]\in K_0(R)\), a fronteira externa e a classe \([F]^{-1}\in\operatorname{Wh}(C_{15})\) são objetos diferentes. O primeiro depende da fronteira externa; não calcula nem decide a classe de Whitehead.

## 5. Reconciliação AH.7.431–433

- **AH.7.431:** manter o pareamento de \(\mu_{30}\) como lema correto; corrigir a imagem combinada de unidades reais + raízes para ordem 40. A unidade \(1+t\) é uma contribuição separada que dá a inclusão inferior de ordem 80.
- **AH.7.432:** manter a prova de infinitude da classe de \(F\); não confundir esse resultado com coordenatização integral ou comparação de todos os multiplicadores.
- **AH.7.433:** manter \(\operatorname{rank}\operatorname{Wh}(C_{15})=4\), \(F(\zeta_3)=1\), \(F(\zeta_5)=\zeta_5^3\) e o vetor logarítmico numérico. Reformular o “suporte” como projeção racional trivial nos componentes de ordens 3 e 5; não afirmar coordenada integral nula em base não construída.

Foi detectado no HEAD durante a auditoria um arquivo AH.7.434 sobre relação entre unidades circulares e base candidata. Ele não integra a auditoria matemática atual e não foi validado; fica registrado como alteração concorrente observada, sem endosso.

## 6. Estado editorial

O repositório contém 30 capítulos numerados em `docs/pesquisa/01–30` e 43 documentos em `fundamentos/01–43`. O capítulo 30 tem contradições internas: o cabeçalho e a seção 30.6 dizem que a classe residual permanece aberta, enquanto a seção 30.10 já registra a prova de infinitude AH.7.432. O sumário editorial ainda diz que a torção residual permanece em aberto sem distinguir não trivialidade/infinitude provadas de coordenadas e comparação de multiplicadores pendentes. O README raiz ainda identifica AH.7.429 como último estado.

Os índices `indice-mestre.md` e `diario_de_pesquisa/README.md` já contêm entradas AH.7.431–433, mas foram acrescentadas em posições tardias e coexistem com outros arquivos de mesmos códigos AH datados de 17/12/2026. Os links devem usar título, data e caminho, não somente código.

## 7. Publicação pública

O workflow “Publicar site no GitHub Pages” concluiu com sucesso no run 53030573659, associado ao commit `3caa8d7db071e5a3e75edd142cce4471c718ab73`; build, verificações essenciais e deploy passaram. Isso comprova o sucesso do workflow e o envio do artefato. A abertura direta da URL pública falhou neste ambiente (erro interno do navegador; tentativa de rede independente sem resolução DNS). Portanto, a página está **publicada pelo workflow, mas ainda não confirmada por leitura independente da URL**. Não declarar equivalência pública/HEAD até a conferência externa ser possível.

## 8. Decisão e próxima ação autorizada

**AH.7.431 não está homologada na redação atual.** Aceita-se o pareamento de \(\mu_{30}\) como lema; corrige-se a ordem da imagem combinada para 40. A imagem total \(\operatorname{im}\Delta\) contém o subgrupo de ordem 80 gerado por \(1+t\) e \(-1\); a inclusão superior e, portanto, a ordem exata da fronteira continuam sob auditoria.

Próxima ação: terminar a lista completa dos geradores de Sinnott, simplificar algebricamente as razões do divisor 5 antes de reduzi-las, calcular todas as imagens em \(D=\mathbb F_{25}\) e \(C_0\), e então corrigir/homologar AH.7.431 ou rebaixá-la a lema parcial. Nenhuma nova demonstração de coordenadas de Whitehead deve preceder essa reconciliação.


## 10. Reconciliação documental executada após a auditoria

Sem apagar os registros anteriores, foram anexadas notas de correção aos arquivos AH.7.428 (correção das reduções), AH.7.430 (ordem da imagem real) e AH.7.431 (pareamento de μ₃₀ válido, conclusão de ordem 80 corrigida); AH.7.433 recebeu nota limitando a afirmação de suporte a projeções racionais. O capítulo 30, o sumário editorial, o README raiz, o diário e o índice-mestre foram atualizados para separar: (i) não trivialidade e infinitude de F provadas; (ii) posto 4; (iii) fronteira externa com ordem ainda 1 ou 2; (iv) coordenadas integrais e comparação de multiplicadores em aberto.

Durante esta auditoria surgiram commits concorrentes AH.7.434 e AH.7.435. AH.7.434 contém uma relação multiplicativa exata entre unidades e propõe uma base candidata; AH.7.435 certifica intervalarmente independência multiplicativa. Esses arquivos não foram objeto da auditoria matemática AH.7.431 e não foram usados para sustentar a conclusão sobre a fronteira. A independência de três unidades e o posto completo não provam índice 1; a família continua candidata até o índice ser determinado.

O workflow mais recente após as correções documentais está enfileirado no run 53031799601, para o commit 85cee41eb22ef75730c5af0548a1fdfe724a896b. A URL pública continua sem leitura independente neste ambiente; portanto o deploy atual não será declarado confirmado até a página ser aberta e seu conteúdo comparado com esse commit.


## 11. Fechamento posterior da auditoria — AH.7.443–444-C15

A AH.7.443-C15 corrigiu a base integral das unidades reais: a base é ((\xi_2,\xi_4,u_5)), enquanto ((\eta_2,\eta_4,u_5)) tem índice 4. A AH.7.444-C15 completou a inclusão superior da imagem externa usando também (lambda=1-\zeta_{15}), com a condição de compatibilidade (e+2c\equiv0\pmod4). O expoente (e) de (lambda) é par, de modo que a redução externa pertence a (langle y\rangle). Com a inclusão inferior já dada por (1+t) e (-1), resulta
[
\operatorname{im}\Delta=\mathbb F_3^\times\times\langle y\rangle,
\quad |\operatorname{im}\Delta|=80,
\quad |\operatorname{im}\partial|=2.
]
Assim, a dicotomia da auditoria anterior está resolvida: a fronteira externa tem imagem (C_2), e o módulo de colagem (P_{(1,1-x)}) representa o elemento não nulo de (K_0(R)). Isso não resolve a classe residual em (operatorname{Wh}(C_{15})), nem suas coordenadas integrais.


## 12. Fechamento da base integral — AH.7.446-C15

A AH.7.446-C15 concluiu a passagem do reticulado de unidades para o grupo de Whitehead. A estrutura do pullback \(R=A\times_{C_0}B\) dá a congruência \(6m-5a-2c-4b\equiv0\pmod8\), cujo reticulado tem base \((3,2,0,0),(6,0,1,0),(3,0,0,1),(4,0,0,0)\). Quatro unidades \(V_1,\ldots,V_4\), com inversos integrais explícitos, realizam essa base.

Pelo teorema de Bass–Milnor–Serre, \(SK_1(\mathbb Z[C_{15}])=0\), e pelo teorema de Higman a torção das unidades é \(\{\pm C_{15}\}\). Portanto as classes \([V_i]\) formam uma base integral de \(\operatorname{Wh}(C_{15})\). A unidade residual tem a identidade \(U_4=V_2^2V_4^{-3}\), de modo que
\[
[F_3^{(4)}]=(0,2,0,-3),\qquad [F_3^{(4)}]^{-1}=(0,-2,0,3).
\]
A lacuna das coordenadas integrais foi fechada. Permanecem a comparação dos demais multiplicadores admissíveis e a interpretação geométrica dessas coordenadas.
