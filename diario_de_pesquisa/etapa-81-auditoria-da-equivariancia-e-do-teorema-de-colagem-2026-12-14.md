# Etapa 81 — Auditoria da equivariância e do teorema de colagem — 14/12/2026

## 1. Fonte primária e resultado de equivariância

KWZ24, seção 5, trabalha com o invariante de Khovanov por curvas imersas Kh~(T) de um Conway tangle apontado. O Teorema 5.2 afirma:

Kh~(tau(T)) = tau(Kh~(T)), para todo tau em Mod(S²₄), e afirma a relação análoga para BN~.

A identificação entre a esfera de quatro punctures abstrata e a fronteira do tangle usa a parametrização da Figura 13(a); a naturalidade é afirmada sobre F₂. Portanto, conhecida a classe de mapeamento de fronteira tau, o transporte das curvas é rigoroso.

Fonte: KWZ24, §5, Teorema 5.2, pp.1497–1498. https://doi.org/10.1112/S0010437X24007152

## 2. O que o teorema de colagem realmente diz

KWZ24, Teorema 5.8 (referindo KWZ19, Teorema 1.9), considera um link L=T₁∪T₂ obtido ao colar dois Conway tangles apontados com orientações compatíveis. O resultado é:

Kh~(L) ⊗ V ≅ HF(Kh~(T₁*), Kh~(T₂)),

e uma fórmula análoga envolvendo BN~(T₂). O lado direito é um pareamento de Floer entre multicurvas. Não é a união disjunta das multicurvas dos dois tangles. O teorema não afirma que o invariante do tangle-sum T_b seja a união dos invariantes das duas parcelas, nem que cada componente especial/racional de um summand sobreviva individualmente no invariante do tangle resultante.

Fonte: KWZ24, §5.2, Teorema 5.8, p.1499. https://doi.org/10.1112/S0010437X24007152

## 3. Aplicação à construção de T_b

KWZ24 §7.8 afirma que T_b é obtido pela soma de duas cópias de T_{4_1}, após girar uma delas por pi/2. A Tabela 2 registra componentes especiais nos slopes infinito e 4 e uma componente racional em 15/4. KWZ24 §7.6 e Tabela 1 registram para T_{4_1} componentes especiais em infinito e uma componente racional em 4.

É tentador associar os slopes infinito e 4 do T_b aos componentes especiais das duas cópias, e associar 15/4 à componente racional da cópia girada. Mas o artigo não afirma tal correspondência componente a componente. Os dados tabulados do tangle-sum são o resultado de um cálculo do invariante do tangle completo; não autorizam, por si sós, uma identificação das curvas de cada summand com curvas individuais do resultado.

Fonte: KWZ24, §7.6, §7.8, Tabelas 1 e 2, pp.1517–1519. https://doi.org/10.1112/S0010437X24007152

## 4. Auditoria da matriz da Etapa 80

A matriz A=[[0,1],[-1,4]] satisfaz as condições algébricas f(infinito)=4 e f(4)=15/4, e é única em PSL(2,Z) sob essas duas condições. Sua fatoração, na convenção (q,p), é A=U⁴S, com U=[[1,0],[1,1]] e S=[[0,1],[-1,0]]. Isto é uma dedução algébrica correta.

Correção interpretativa: a hipótese de que os slopes comparados são imagens dos mesmos componentes de um summand não foi demonstrada. Logo, a matriz não é, no estado atual, uma reconstrução da rotação de T_b. É somente a única transformação modular que satisfaria duas correspondências escolhidas a partir dos dados da tabela.

A inferência deve permanecer condicional e não deve ser apresentada como evidência independente da rotação.

## 5. Consequência metodológica

A estratégia correta tem duas etapas independentes:
1. Determinar geometricamente a classe de mapeamento tau da rotação de pi/2, usando a identificação de fronteira da Figura 13 e as marcações do tangle.
2. Aplicar o Teorema 5.2 para transportar o invariante do summand girado; em seguida, calcular o invariante do tangle-sum completo por uma operação algébrica apropriada (ou pelo diagrama/código kht++), sem supor que componentes individuais persistam.

A ação de Mod(S²₄) sobre as curvas é conhecida por equivariância; o problema pendente é identificar a classe tau e compreender a operação de soma no nível do complexo/invariante.

## 6. Plano de verificação computacional

O banco kht++ contém entradas exatas para T_{4_1} e T_b. O programa também possui a opção --sum, mas a documentação indica que ela empilha tangles em uma ordem determinada e não codifica automaticamente a rotação tridimensional nem a marcação de fronteira.

Próximos testes: localizar a entrada exata de cada cópia de T_{4_1} e o diagrama da rotação usado no atlas; reconstruir a palavra de tangle correspondente à cópia girada, preservando orientação e marcação; testar se a composição/soma produz a palavra de T_b após isotopia e convenções documentadas; comparar os invariantes computados, sem inferir previamente uma matriz a partir da saída; apenas depois, relacionar a transformação geométrica ao PSL(2,Z).

## 7. Classificação

- Teorema publicado: Kh~ é equivariante pela ação de Mod(S²₄), KWZ24 Teorema 5.2.
- Teorema publicado: o fechamento de dois tangles é calculado por Floer pairing, KWZ24 Teorema 5.8.
- Fato publicado: T_b é tangle-sum de duas cópias de T_{4_1}, uma girada por pi/2, KWZ24 §7.8.
- Fato publicado: Tabela 2 lista slopes especiais infinito e 4 e racional 15/4 para T_b.
- Dedução algébrica: a única matriz que leva infinito↦4 e 4↦15/4 é [[0,1],[-1,4]].
- Não demonstrado: que essas duas correspondências representam o transporte de componentes do mesmo summand.
- Não demonstrado: que [[0,1],[-1,4]] é a classe de mapeamento da rotação espacial.
- Correção da Etapa 80: a matriz deve permanecer classificada apenas como solução condicional de duas equações, não como identificação apoiada de forma independente pelos invariantes de T_b.

Nenhuma alegação de novidade.

## Refinamento posterior — Etapa 82

A inspeção de `sources/headers/Complex.h` do kht++ confirmou a semântica exata de `operator+`: produto tensorial dos complexos associado à soma vertical de dois tangles 2-2, sendo `cx2` o tangle inferior. `sources/headers/tanglesums.h` lê os dois arquivos de curvas, converte-os em complexos, aplica `cx1+cx2`, cancela e limpa o resultado. A rotina não realiza a rotação de pi/2; o summand girado deve ser fornecido já com sua marcação e orientação corretas. Ver Etapa 82.
