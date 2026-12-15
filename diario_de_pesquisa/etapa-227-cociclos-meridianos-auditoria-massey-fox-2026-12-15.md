# Etapa 227 — Cociclos meridianos na resolução de Fox e auditoria da construção de Massey — 15/12/2026

## 1. Objetivo e resultado honesto

A Etapa 226 deixou como tarefa construir o produto de Massey triplo diretamente na resolução de Fox. Nesta etapa separam-se os dados que já podem ser escritos explicitamente daqueles que exigem estrutura adicional.

A resolução celular assférica da Etapa 219 e os diferenciais exatos da Etapa 220 determinam o complexo de cadeias. Eles não determinam, isoladamente, uma aproximação diagonal celular. Sem uma diagonal (ou uma estrutura cochain/A-infinito equivalente), não existe ainda uma fórmula justificada para o produto cup em nível de cochains, e portanto não se podem escrever cochains primitivas para os produtos cup nem o representante de Massey triplo.

O avanço concreto desta etapa é identificar explicitamente os três cociclos meridianos no complexo de cochains trivial, provar sua independência e registrar precisamente o dado geométrico que falta para prosseguir sem circularidade.

## 2. Complexo de cochains com coeficientes triviais

Da resolução livre de comprimento dois
\[
0\to (\mathbb ZG)^2\xrightarrow{d_2}(\mathbb ZG)^3
\xrightarrow{d_1}\mathbb ZG\xrightarrow{\varepsilon}\mathbb Z\to0
\]
e da avaliação pela augmentação, a Etapa 220 obteve o complexo
\[
0\longrightarrow\mathbb Z
\xrightarrow{\delta^0=0}\mathbb Z^3
\xrightarrow{\delta^1=0}\mathbb Z^2
\longrightarrow0.
\]
Assim,
\[
H^1(G;\mathbb Z)=\mathbb Z^3,\qquad H^2(G;\mathbb Z)=\mathbb Z^2.
\]

Na base dual às arestas celulares (e_a,e_b,e_c), os três cociclos meridianos são os funcionais
\[
u_a=(1,0,0),\quad u_b=(0,1,0),\quad u_c=(0,0,1).
\]
Eles representam os homomorfismos (G\to\mathbb Z) que enviam, respectivamente, um dos geradores (a,b,c) a 1 e os outros a 0. Os relatores são comutadores iterados, logo têm soma de expoentes zero em cada gerador; portanto esses homomorfismos estão bem definidos.

Sob a identificação de meridianos da Etapa 218, (a=m_2,b=m_1,c=m_3). Logo a ordem ((a,b,c)) corresponde a ((\mu_2,\mu_1,\mu_3)), e qualquer comparação com a fórmula da Etapa 226 precisa respeitar essa permutação.

## 3. Por que os diferenciais de Fox não bastam para o produto

O diferencial (d_2) registra as derivadas primeiras de Fox dos relatores. Aplicar (operatorname{Hom}_{\mathbb ZG}(-,\mathbb Z)) e a augmentação fornece os grupos e diferenciais aditivos. Contudo, o produto cup exige uma aplicação de cadeia diagonal
\[
\Delta:C_*(\widetilde M)\longrightarrow
C_*(\widetilde M)\otimes C_*(\widetilde M)
\]
equivariante para a ação de (G), ou um modelo equivalente de cochains com produto coerente.

A diagonal de Alexander–Whitney existe em uma triangulação simplicial singular/triangulada. Mas não é correto atribuí-la automaticamente às bases de células da apresentação de Fox: é preciso fornecer a triangulação, a aplicação celular correspondente e a cadeia de homotopias que transporta o produto para a espinha de duas células.

Em particular:
- (\delta^1=0) mostra que toda 1-cochain é cociclo no complexo trivial, mas não determina o produto de duas 1-cochains;
- o fato de a classe cup ser zero garante que, para um produto cochain corretamente definido, existe uma cochain primitiva, mas não fornece seus coeficientes;
- a escolha dessas primitivas integra um sistema definidor de Massey e influencia o representante, embora a classe final tenha a indeterminação descrita na Etapa 226.

## 4. Auditoria de convenções

A apresentação usa (a=m_2,b=m_1,c=m_3). A Etapa 226 escreveu o produto na ordem das componentes ((1,2,3)). Portanto, a tripla de cociclos na ordem das letras da apresentação é ((u_b,u_a,u_c)), não ((u_a,u_b,u_c)), se (u_a,u_b,u_c) forem identificados diretamente com os meridianos (m_2,m_1,m_3).

Essa permutação é relevante: produtos de Massey são sensíveis à ordem e convenções de sinal. Não se deve transportar (pm(\mu_1-\mu_3)) para coordenadas de (H^2) da resolução de Fox sem construir também a aplicação de comparação entre as bases celulares e a base de fronteira.

## 5. Verificações reproduzíveis

O script `scripts/borromean_massey_fox_audit.py` verifica exatamente:
1. os dois relatores têm soma de expoentes zero em (a,b,c);
2. os três vetores coordenados formam a base de (H^1\cong\mathbb Z^3) no complexo trivial;
3. as diferenciais cochain trivializadas são as matrizes nulas de tamanhos (3\times1) e (2\times3);
4. a correspondência dos geradores com os meridianos é (a\mapsto m_2,b\mapsto m_1,c\mapsto m_3).

O script **não** calcula diagonal, produto cup em nível de cochains, cochains primitivas ou produto de Massey. Essas operações permanecem fora do seu escopo.

## 6. Resultado e bloqueio técnico

**Estabelecido:**
- cociclos meridianos explícitos na base da resolução;
- independência e geração de (H^1);
- correspondência correta entre letras da apresentação e componentes do enlace;
- necessidade matemática de uma diagonal/cochain model para construir o sistema definidor.

**Ainda não estabelecido:**
- uma diagonal (G)-equivariante explícita para a espinha;
- o produto cup em nível de cochains nessa base;
- as duas cochains homotópicas que definem o produto triplo;
- o cociclo final em (C^2) e sua comparação integral com a fronteira.

A etapa, portanto, não reivindica ter construído o produto de Massey algebricamente. Ela fecha a identificação dos representantes de grau um e impede um salto ilegítimo dos diferenciais de Fox para a estrutura multiplicativa.

## 7. Próxima etapa

Construir uma triangulação explícita do exterior dos Borromeanos (por exemplo, a partir da decomposição ideal em dois octaedros, truncando as cúspides) e uma cadeia de comparação entre seu complexo simplicial e a espinha de Wirtinger. Usar Alexander–Whitney na triangulação, transportar as classes meridianas, e calcular os produtos e o sistema definidor. Só depois comparar o cociclo resultante com a classe de fronteira de Massey da Etapa 226.
