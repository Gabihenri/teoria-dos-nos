# Etapa 583-CZ.3-AH.7.396 — cisão e contratibilidade do cone candidato sobre Z[C7]

**Data:** 31/12/2026  
**Repositório:** `Gabihenri/teoria-dos-nos`  
**Branch:** `main`

## 1. Correção da questão de projetividade

A etapa 395 retirou corretamente a inferência inválida de que a projetividade de (J) faria cindir a sequência (0\to J\to R\to\mathbb Z/2\to0). Nesta etapa, avançamos condicionalmente a partir da exatidão integral do complexo candidato.

Seja (R=\mathbb Z[C_7]), e considere o complexo finito
[
0\longrightarrow C_3\xrightarrow{d_3}C_2\xrightarrow{d_2}C_1\xrightarrow{d_1}C_0\longrightarrow0,
]
com cada (C_i) livre de posto finito sobre (R), e (d_1) sobrejetiva.

**Lema.** Se o complexo é exato como complexo de (R)-módulos e (C_0) é projetivo, então o complexo é split-exato e contratível (R)-linearmente.

**Prova.** Como (d_1:C_1\to C_0) é sobrejetiva e (C_0) é projetivo, a sequência
[
0\to Z_1\to C_1\xrightarrow{d_1}C_0\to0
]
se divide. Logo (Z_1\) é somando direto de (C_1), portanto projetivo. Pela exatidão, (d_2:C_2\to Z_1) é sobrejetiva; como (Z_1) é projetivo, a sequência (0\to Z_2\to C_2\to Z_1\to0) também se divide e (Z_2) é projetivo. Repetindo, obtém-se a cisão em todos os graus. As cisões fornecem uma contração (R)-linear. (square)

## 2. Aplicação ao cone candidato

Para as matrizes do cone listadas na etapa 395:
- (C_0\cong R) é livre;
- (d_1=(1-t,1):R^2\to R) é sobrejetiva, pois a segunda componente é a identidade;
- as composições consecutivas foram verificadas como nulas nas matrizes circulantes de dimensão 7;
- os cálculos algébricos das etapas anteriores identificam os núcleos/imagens nos graus superiores e inferiores, mas a certificação completa deve ser formalizada e revisada antes de homologação.

**Conclusão condicional:** se a exatidão integral alegada para todas as posições for confirmada como exatidão de (R)-módulos (não apenas de grupos abelianos), então o cone será automaticamente split-exato e contratível (R)-linearmente. Nesse caso, a preocupação anterior de não projetividade de (J) não constitui obstrução: a própria exatidão e a sobrejetividade de (d_1) forçam (J\cong Z_2) a ser projetivo.

Não se declara ainda uma contração explícita nem se identifica o cone com o complexo relativo de uma equivalência celular geométrica.

## 3. Checagem matricial reproduzida

Representando (R) na base ((1,t,\ldots,t^6)), a multiplicação por cada elemento de (R) é uma matriz circulante integral (7\times7). Para as matrizes candidatas, os postos racionais obtidos são:
[
\operatorname{rank}_{\mathbb Q}(d_1)=
\operatorname{rank}_{\mathbb Q}(d_2)=
\operatorname{rank}_{\mathbb Q}(d_3)=
\operatorname{rank}_{\mathbb Q}(d_4)=7.
]
As três composições consecutivas são matrizes nulas:
[
d_1d_2=0,\qquad d_2d_3=0,\qquad d_3d_4=0.
]
Essas verificações são consistentes com a exatidão, mas os postos racionais, isoladamente, não certificam índices integrais. A prova integral deve continuar baseada nas identificações de redes e nos quocientes de imagem/núcleo, com certificado computacional reprodutível.

## 4. Estado epistemológico

| Item | Estado |
|---|---|
| (d_1) sobrejetiva | Direto da segunda componente identidade |
| Composições consecutivas nulas | Verificação matricial exata |
| Postos racionais das quatro diferenciais | Verificados por matrizes inteiras |
| Exatidão integral em todos os graus | Requer consolidação formal em certificado único |
| Lema “exato + (C_0) projetivo + (d_1) sobrejetiva implica split-exato” | Demonstrado |
| Contratibilidade (R)-linear do cone específico | Condicional à exatidão integral completa |
| Identificação com cone geométrico de equivalência celular | Em aberto |
| Torção específica em (\operatorname{Wh}(C_7)) | Em aberto |

## 5. Próximo passo

Formalizar num verificador único as identidades de mapas de cadeias, bases integrais dos núcleos e índices das imagens em todos os graus. Em paralelo, justificar geometricamente que o mapa semilinear corresponde a uma equivalência celular efetiva. Só então a contratibilidade do cone poderá ser usada para calcular a torção de Whitehead.

Nenhum resultado de CI ou homologação é reivindicado nesta etapa.
