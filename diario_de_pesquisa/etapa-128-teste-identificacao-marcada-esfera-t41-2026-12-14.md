# Etapa 128 — Teste da identificação marcada da esfera quatro-puncturada para T₄₁ — 14/12/2026

## 1. Pergunta

A parametrização padrão de \(S^2_{4,*}\) apresentada por Kotelskiy–Watson–Zibrowius (KWZ24), Figura 13, identifica de modo verificável os quatro extremos do tangle \(T_{4_1}\) da Tabela 1? Em particular, permite transportar para \(T_{4_1}\) o puncture especial desenhado no canto superior esquerdo da Figura 13(a)?

## 2. O que KWZ24 efetivamente especifica

Na §5.1, KWZ24 define \(T\) como um Conway tangle orientado e apontado: um dos quatro extremos é escolhido como distinguido e marcado por \(*\). O objeto de curvas é construído na esfera \(S^2_{4,*}\), que tem três punctures não especiais e um especial.

O texto separa duas etapas:
1. a construção algébrica a partir do tangle;
2. a correspondência entre complexos e multicurvas, que usa a parametrização da esfera quatro-puncturada.

Nas linhas correspondentes à Figura 13, os autores afirmam que \(S^2_{4,*}\) pode ser identificado com \(\partial B^3\setminus\partial T\) usando a parametrização mostrada na Figura 13(a). A Figura 13(b,c) apresenta os dois arcos pontilhados da parametrização no modelo da esfera. O Exemplo 5.4 esclarece que esse desenho ilustra o pretzel \(P_{2,-3}\), usado como exemplo recorrente.

A Remark 5.3 é decisiva: sobre \(\mathbb F_2\), o extremo distinguido só intervém na segunda etapa da construção; fora da característica 2, a escolha também afeta os sinais das identificações algébricas. Portanto, o extremo distinguido é um dado real do tangle apontado, mesmo quando não altera a primeira etapa sobre \(\mathbb F_2\).

Fonte primária: KWZ24, §5.1, pp. 1497–1498, Figura 13 e Remark 5.3. DOI 10.1112/S0010437X24007152.

## 3. Auditoria visual do \(T_{4_1}\) da Tabela 1

A Figura da Tabela 1, p. 1512, apresenta o diagrama de \(T_{4_1}\) com quatro extremos e as curvas internas. A inspeção direta da página mostra:
- os quatro extremos aparecem sem rótulos individuais;
- nenhum deles está marcado por uma estrela;
- não são desenhados, nesse diagrama, os dois arcos pontilhados da parametrização de \(S^2_{4,*}\);
- não há legenda que identifique um extremo do diagrama de \(T_{4_1}\) com o extremo especial da Figura 13(a).

A mesma página informa que os cálculos de \(\widetilde{\mathrm{Kh}}\) foram feitos com o programa [Zib21] e remete a [KWZ21a] para os dados brutos e as orientações dos tangles usados para fixar a graduação absoluta \(\delta\). Essa referência às orientações não equivale a uma identificação do puncture especial.

Na §7.6, os autores afirmam que o exterior do figure-eight é o recobrimento duplo ramificado de \(T_{4_1}\), e que escolher a outra strong inversion produz o tangle mirror. O texto não associa uma dessas inversões a um dos quatro extremos da figura da Tabela 1.

Na §7.8, \(T_b\) é descrito como soma de duas cópias de \(T_{4_1}\), depois de girar uma delas por \(\pi/2\). Também não são enumerados ali os extremos de cada fator, nem o transporte do puncture especial.

Fonte primária: KWZ24, §7.6–7.8, pp. 1517–1519, Tabela 1 e Tabela 2.

## 4. Por que a estrela da Figura 13(a) não pode ser transferida automaticamente

A estrela no canto superior esquerdo da Figura 13(a) pertence ao desenho do pretzel \(P_{2,-3}\), que serve de exemplo para explicar a parametrização. Ela fixa o puncture especial daquele modelo ilustrativo.

O fato de KWZ24 usar essa figura para explicar a identificação geral não fornece, por si só, uma bijeção rotulada entre:
- os quatro extremos do diagrama de \(T_{4_1}\) na Tabela 1;
- os quatro extremos do tangle ilustrado na Figura 13(a);
- os quatro punctures do modelo \(S^2_{4,*}\).

Uma identificação entre duas esferas com quatro punctures exige uma correspondência dos punctures. Para que seja uma identificação apontada, ela também precisa enviar o extremo distinguido ao puncture especial. O artigo fornece a convenção do modelo e o exemplo, mas não imprime essa correspondência para o diagrama específico de \(T_{4_1}\).

Consequentemente, a frase “o puncture especial é o superior esquerdo” é verdadeira para o modelo ilustrado na Figura 13(a), mas não está demonstrada como descrição de um extremo do diagrama de \(T_{4_1}\) da Tabela 1.

## 5. O que pode ser concluído com os dados existentes

Combinando as Etapas 126–127 com a fonte primária:
1. Uma direção de Sakuma, uma vez escolhida para uma strong inversion concreta, determina um dos quatro extremos do tangle quociente por meio do extremo inicial do arco orientado.
2. A escolha de um extremo especial em KWZ determina o puncture especial de \(S^2_{4,*}\).
3. Para afirmar que esses dois dados coincidem, ainda precisamos de uma identificação marcada da fronteira entre o tangle quociente da strong inversion e o modelo de KWZ.
4. A Figura 13(a) fornece a marcação do exemplo pretzel, mas não identifica qual extremo da Figura/Tabela de \(T_{4_1}\) corresponde a ela.
5. A orientação superior \((1,0)\) e a inferior \((0,1)\) da palavra kht++ de \(T_{4_1}\), auditadas nas Etapas 108, 110 e 116, são setas nos cortes do diagrama de Morse. Não substituem a marcação do extremo especial.

## 6. Dados mínimos que fechariam a identificação

Há duas formas suficientes de fechar a lacuna:

**Alternativa A — dado diagramático:** uma versão do diagrama de \(T_{4_1}\) que marque explicitamente o extremo \(*\), rotule os outros três extremos e indique os dois arcos parametrizadores da fronteira, com a orientação cíclica.

**Alternativa B — dado topológico:** uma descrição explícita do homeomorfismo de fronteira entre o quociente \(B^3=M/h\) da strong inversion escolhida e o modelo padrão de \(S^2_{4,*}\), especificando a imagem dos quatro extremos, do extremo inicial determinado pela direção de Sakuma e dos dois arcos parametrizadores.

Para \(T_b\), ainda seria necessário especificar como essa identificação é transportada nos dois fatores da soma e pela rotação de \(\pi/2\).

## 7. Resultado e classificação

- **Fato publicado:** KWZ24 trabalha com tangles orientados e apontados; um extremo distinguido define o puncture especial.
- **Fato publicado:** a parametrização padrão é ilustrada na Figura 13; o exemplo da figura é o pretzel \(P_{2,-3}\).
- **Fato visual verificado:** o diagrama de \(T_{4_1}\) da Tabela 1 não marca um dos quatro extremos com \(*\) e não desenha os arcos parametrizadores.
- **Fato publicado:** as duas strong inversions do figure-eight dão tangles relacionados por mirror; \(T_b\) é soma de dois \(T_{4_1}\), um girado por \(\pi/2\).
- **Construção disponível:** uma direção de Sakuma seleciona um extremo do tangle quociente, como nas Etapas 126–127.
- **Não determinado:** qual extremo do \(T_{4_1}\) da Tabela 1 corresponde ao puncture especial do modelo de KWZ.
- **Não determinado:** qual das duas strong inversions e qual direção de Sakuma estão associadas à apresentação concreta usada na Tabela 1.
- **Não determinado:** o transporte do puncture especial e dos arcos parametrizadores na construção de \(T_b\).
- **Sem alegação de originalidade ou prioridade.** A conclusão é uma auditoria do que as fontes publicadas especificam.

## 8. Referências

- A. Kotelskiy, L. Watson e C. Zibrowius, “Thin Links and Conway Spheres”, *Compositio Mathematica* 160 (2024), 1467–1524, especialmente §5.1, Figura 13, Remark 5.3, §7.6–7.8 e Tabelas 1–2. DOI: 10.1112/S0010437X24007152. https://doi.org/10.1112/S0010437X24007152
- KWZ21a, dados computacionais citados na legenda da Tabela 1: https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres.html
- Página do atlas para \(T_{4_1}\): https://cbz20.raspberryip.com/code/khtpp/examples/ThinLinksAndConwaySpheres/T_4_1.html
- Diário de pesquisa, Etapas 85, 98, 107–110, 116, 119 e 126–127.
