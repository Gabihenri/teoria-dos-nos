# Realização explícita de s₄(0) na base kht++ e preparação do teste de D₀ — 14/12/2026

**Autor:** Leandro Sabino dos Santos  
**Estado:** cadeia tipo D de uma realização de s₄(0) localizada em fonte primária computacional; ação de D₀ e equivalência graduada ainda não calculadas.

## 1. Fonte primária e identificação do registro

Foi localizada e aberta a página pública:

https://cbz20.raspberryip.com/code/khtpp/examples/braids/3_1.html

O cabeçalho da página identifica:
- diretório: `examples/braids/3_1`;
- dado de entrada: `r0.y1.x0.y1.u0`;
- braid de origem: `[1,1,1]`;
- cálculo gerado pelo kht++ em agosto de 2021.

O rótulo `3_1` identifica o exemplo do banco de dados. A informação textual da página não deve ser confundida com uma prova de que o objeto geométrico em estudo é o nó trefoil fechado; o dado relevante aqui é o cálculo de multicurvas de Khovanov para o objeto de quatro pontas registrado nessa página.

## 2. Cadeia tipo D explícita para s₄(0)

Na seção “Khovanov multicurve”, opção `-c2-d`, a página lista quatro componentes especiais (s_4(0)). Uma delas é:

```text
h = -6, q = -19, δ = -7/2
⬯ ~~S~> ⬮ —> ⬮ ~> ⬮ —> ⬮ ~> ⬯ —> ⬯ <~ ⬮ <— ⬮ <~ ⬮ <— ⬮ <~ ⬯ <—
s4(0), q̄ = -14, δ_| = -4
```

A página apresenta ainda três outras cópias de (s_4(0)), com os seguintes dados iniciais e metadados de componente:

| Cópia | h inicial | q inicial | δ inicial | q médio da componente | δ vertical |
|---|---:|---:|---:|---:|---:|
| 1 | -6 | -19 | -7/2 | -14 | -4 |
| 2 | -10 | -25 | -5/2 | -20 | -3 |
| 3 | -13 | -29 | -3/2 | -24 | -2 |
| 4 | -12 | -27 | -3/2 | -22 | -2 |

**Cuidado de interpretação:** segundo a documentação oficial do kht++, a tripla ((h,q,\delta)) antes da cadeia fornece a graduação do primeiro gerador. O (q) após a cadeia é a média das graduações quânticas da componente, e (\delta_{|}) é a graduação vertical da componente. Não se deve atribuir o par final a cada gerador individual.

A cadeia é cíclica: a última seta fecha no primeiro gerador. Sua leitura completa exige respeitar os tipos de idempotente e os graus das setas descritos em `docs/Output.md` no repositório cbz20/khtpp.

## 3. O que este achado resolve

1. Há um exemplo verificável de (s_4(0)) com cadeia tipo D explícita, não apenas uma ilustração geométrica.
2. O primeiro gerador e sua graduação estão identificados para cada cópia.
3. Existem quatro cópias da componente (s_4(0)) nessa opção de cálculo, em graduações de componente distintas.
4. O registro permite escolher uma cópia concreta para uma reconstrução algébrica, evitando misturar componentes diferentes.

## 4. O que não resolve

A cadeia, por si só, não especifica a ação do mapping class (D_0) sobre o objeto. Em particular, ainda não temos:
- uma representação geométrica parametrizada da curva correspondente à cópia escolhida;
- a identificação dos pontos de interseção com os dois arcos parametrizadores de Khovanov;
- a permutação induzida por (D_0) nos geradores;
- um mapa de tipo D que comute com as estruturas pertinentes;
- a prova de que tal mapa é homogêneo;
- o grau desse mapa ou eventual shift absoluto.

A naturalidade da construção sob mapping classes transporta o invariante do tangle transformado para a multicurva transformada. Ela não fornece automaticamente um automorfismo da cadeia exibida para o mesmo tangle.

## 5. Plano de cálculo para a cópia escolhida

Para a primeira cópia, cuja graduação inicial é ((-6,-19,-7/2)), a próxima etapa deve ser:

1. Obter o arquivo bruto `cxKhr-c2-d` e, se disponível, o diagrama vetorial associado à página.
2. Decodificar a cadeia cíclica em uma lista ordenada de geradores, idempotentes e setas, com graus individuais.
3. Reconstruir a curva imersa e a sua posição relativa aos arcos parametrizadores; não inferir coordenadas apenas da palavra algébrica.
4. Aplicar (D_0(x,y)=(x+2y,y)) à representação geométrica, mantendo explícita a convenção de lift e os endpoints.
5. Comparar a curva resultante com a original por homotopia livre e regular homotopia, incluindo a ordem dos cruzamentos.
6. Só depois construir, se existir, o mapa de tipo D e testar a homogeneidade em cada gerador.

Se o arquivo bruto ou a figura não contiverem informação suficiente para reconstruir os arcos e a curva, o bloqueio deve ser registrado sem fabricar coordenadas.

## 6. Fontes

1. kht++, registro `examples/braids/3_1`, seção “Khovanov multicurve”, opção `-c2-d`: https://cbz20.raspberryip.com/code/khtpp/examples/braids/3_1.html
2. Documentação de saída do kht++, `docs/Output.md`: https://github.com/cbz20/khtpp/blob/master/docs/Output.md
3. Kotelskiy, Watson e Zibrowius, *Thin links and Conway spheres*, §§5.1, 5.3 e 6.1, DOI 10.1112/S0010437X24007152: https://doi.org/10.1112/S0010437X24007152
4. Kotelskiy, Watson e Zibrowius, *Immersed curves in Khovanov homology*, arXiv:1910.14584: https://arxiv.org/abs/1910.14584

## Conclusão

**Novo dado confirmado:** uma realização computacional pública de (s_4(0)) contém uma cadeia tipo D explicitamente listada, com quatro cópias e graduações iniciais identificáveis.

**Ainda em aberto:** reconstrução geométrica dessa cadeia, ação de (D_0), equivalência de tipo D e shift graduado. A existência da cadeia reduz a lacuna algébrica, mas não resolve por si só a questão de equivariância.
