# Etapa 538 — realização de Nielsen para o grupo triangular — 15/12/2026

## Objetivo

Resolver a lacuna da etapa 537 sobre a potência
\[
z\longmapsto z^u,\qquad u\in(\mathbb Z/\Delta)^\times,
\]
induzida por automorfismos abstratos de
\[
\Gamma(2,3,\Delta)=\langle x,y,z\mid x^2=y^3=z^\Delta=xyz=1\rangle,
\quad \Delta\ge7.
\]

## Teorema de realização aplicável

Usamos o teorema de Nielsen para grupos Fuchsianos finitely generated de Zieschang:

H. Zieschang, “On the Homeotopy Groups of Surfaces”, *Mathematische Annalen* 206 (1973), 1–21. O exemplar consultado identifica *Math. Ann.* 206, 1–21 (1973); DOI não incluído por não ter sido confirmado.

Na formulação do artigo, §8, Teorema (8.1), uma automorfia de um grupo Fuchsiano da apresentação canônica é geométrica se e somente se preserva, até conjugação e potência, os geradores periféricos correspondentes às componentes de borda. Para um orbifold fechado não há geradores de borda/periféricos desse tipo: a condição é vazia. Logo, neste caso, toda automorfia abstrata é geométrica. A discussão do caso geral, incluindo reversões de orientação, é remetida ao §11.

A aplicação exige cuidado: “geométrica” significa induzida por homeomorfismo que normaliza a ação Fuchsiana, e não necessariamente por isometria da métrica hiperbólica escolhida. Não estamos invocando Mostow rigidity.

## Cálculo da ação no gerador elíptico

O orbifold subjacente é a esfera com três pontos cônicos de ordens
\[
2,\quad3,\quad\Delta.
\]
Para \(\Delta\ge7\), essas ordens são distintas. Qualquer homeomorfismo de orbifolds preserva os tipos locais e, portanto, fixa cada ponto cônico individualmente.

O grupo de classes de homeomorfismos da esfera que fixa três pontos individualmente é trivial na componente que preserva orientação. A componente que inverte orientação fornece a única classe adicional. Em torno de cada ponto cônico, a orientação invertida troca o laço periférico positivo por seu inverso. Assim, para o gerador \(z\) do estabilizador de ordem \(\Delta\), a ação exterior é
\[
[z]\longmapsto[z]\quad\text{ou}\quad[z^{-1}].
\]
Conjugação interna não altera a classe exterior. Portanto, a imagem da ação no grupo de unidades é
\[
\operatorname{im}\bigl(\operatorname{Aut}(\Gamma)\to
(\mathbb Z/\Delta)^\times\bigr)=\{1,-1\}.
\]
A inclusão na direção “contida” vem da realização de Nielsen e do argumento dos três pontos; a igualdade vem da identidade e de uma reflexão da esfera que preserva os três pontos como conjunto (ajustada para fixá-los individualmente).

## Consequência para o exemplo da etapa 535

Para \(\Delta=9\),
\[
(\mathbb Z/9)^\times=\{1,2,4,5,7,8\},
\qquad \operatorname{im}=\{1,8\}.
\]
Logo as órbitas geométricas/abstratas do gerador periférico são apenas as órbitas por inversão. Os resíduos \(8\) e \(7\) permanecem em órbitas distintas:
\[
\{8,1\}\ne\{7,2\}.
\]

Isso fecha a lacuna específica sobre a ação dos automorfismos da base. Ainda é preciso explicitar, usando a classificação de extensões centrais, que o parâmetro \(c=sq\bmod\Delta\) representa a classe de extensão na normalização adotada e que isomorfismos dos grupos totais agem exatamente pela ação combinada dos automorfismos da base e da fibra. A etapa não antecipa essa classificação total.

## Precisão sobre o caso euclidiano

O argumento de Nielsen para o caso hiperbólico não deve ser transferido automaticamente a \(\Delta=6\). O orbifold \(S^2(2,3,6)\) é euclidiano; o próprio artigo de Zieschang destaca exceções e tratamento separado para casos euclidianos. Esse caso permanece separado.

## Verificação computacional

O script verifica:
- para \(\Delta\ge7\), a inclusão \(\{1,-1\}\subset(\mathbb Z/\Delta)^\times\);
- que, para \(\Delta=9\), o grupo de unidades tem seis elementos, enquanto a imagem geométrica obtida pelo teorema tem dois;
- que os resíduos \(8\) e \(7\) não se tornam equivalentes por inversão;
- que inclinações primitivas produzem resíduos coprimos com \(\Delta\).

O script não prova o teorema de Nielsen nem a trivialidade do grupo de classes da esfera com três pontos marcados; esses são argumentos matemáticos e topológicos independentes.

## Conclusão

Para a família hiperbólica \(\Delta\ge7\), a imagem induzida por automorfismos abstratos no gerador elíptico de ordem \(\Delta\) é \(\{\pm1\}\), sob a aplicação do teorema de realização de Nielsen ao orbifold fechado de assinatura \((0;2,3,\Delta)\).

A ação sobre a base, portanto, não permite potências unitárias adicionais como \(u=7\pmod9\). O exemplo da etapa 535 sobrevive a esse teste de automorfismos da base. A classificação de isomorfismos dos grupos totais ainda requer a etapa cohomológica seguinte.

## Referência

Zieschang, H. “On the Homeotopy Groups of Surfaces.” *Mathematische Annalen* 206 (1973), 1–21. O texto consultado contém o teorema de Nielsen §8, (8.1), e a extensão ao caso geral no §11. Cópia digital: Niedersächsische Staats- und Universitätsbibliothek Göttingen, volume 206 (1973).

## Próxima etapa

Calcular \(H^2(\Gamma(2,3,\Delta);\mathbb Z)\), identificar precisamente a classe da extensão central proveniente da cirurgia e derivar a ação conjunta de \(u=\pm1\) na base e \(h\mapsto h^{\pm1}\) na fibra. Só então converter a diferença de resíduos em um teorema de não-isomorfismo, se a correspondência cohomológica confirmar essa distinção.

## Dependências

- Etapa 525: grupo triangular.
- Etapa 530: apresentação central de cirurgia.
- Etapas 535–537: resíduo e automorfismos abstratos.

## Homologação

CI aprovada nas execuções `49615140822`, `49615111871` e `49615108945`; job `verify` concluído com `success` nas três.
