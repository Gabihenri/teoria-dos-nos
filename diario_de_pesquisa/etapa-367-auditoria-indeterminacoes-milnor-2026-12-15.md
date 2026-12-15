# Etapa 367 — Auditoria das indeterminações dos invariantes de Milnor — 15/12/2026

## Pergunta

Os invariantes de Milnor de comprimento três e quatro conseguem distinguir a participação do eixo fixo (A) no enlace levantado (L_1\cup L_2\cup L_3\cup A)?

A matriz de ligações certificada na Etapa 366 é:
```
      L1 L2 L3 A
L1     0  0  0  1
L2     0  0  0  1
L3     0  0  0  1
A      1  1  1  0
```

## 1. O subenlace Borromeano

Para o subenlace (L_1\cup L_2\cup L_3), todos os números de ligação par a par são zero. Portanto, a indeterminação do invariante triplo é
[
\Delta_{123}=\gcd(0,0,0)=0.
]
O invariante é inteiro, não apenas uma classe módulo um inteiro positivo.

Meilhan calcula no Exemplo 3.6 de *Linking number and Milnor invariants* que, para a convenção de orientação e ordenação adotada naquele diagrama,
[
\mu(123)=\mu(231)=\mu(312)=1,
]
e as permutações de orientação oposta dão (-1). No nosso registro de Gauss ainda não foram fixados os sinais de cruzamento orientados nem a correspondência completa de orientação com o diagrama publicado. Assim, importamos apenas a conclusão segura:
[
|\mu_{L_1L_2L_3}(123)|=1.
]
A afirmação de sinal fica em aberto.

## 2. Triplos que envolvem o eixo

Para qualquer par distinto (L_i,L_j), o subenlace de três componentes (L_i,L_j,A) tem números de ligação, em valor absoluto,
[
( |lk(L_i,L_j)|,|lk(L_i,A)|,|lk(L_j,A)| )=(0,1,1).
]
Logo a indeterminação do invariante triplo é
[
\Delta_{ijA}=\gcd(0,1,1)=1.
]
Consequentemente, o invariante de Milnor clássico associado a esse triplo só estaria definido em (mathbb Z/1mathbb Z=0). Não há resíduo não trivial que possa ser lido desses triplos sem informação adicional de basing/string link.

## 3. Quatro índices distintos

Para o índice (123A), a indeterminação de comprimento quatro é divisível pelos invariantes de comprimento menor, incluindo os números de ligação. Como
[
|lk(A,L_1)|=|lk(A,L_2)|=|lk(A,L_3)|=1,
]
o máximo divisor comum da indeterminação já é um:
[
\Delta_{123A}=1.
]
Assim, o resíduo clássico de comprimento quatro com os quatro índices distintos é trivial módulo sua indeterminação.

**Cuidado essencial:** isso não prova que um coeficiente inteiro de uma expansão de Magnus de um string link baseado seja zero. O coeficiente depende de uma escolha de basing e não foi calculado. O resultado é apenas que a classe de enlace fechada, com essa indeterminação, não retém um resíduo não trivial.

## 4. Consequência para a estratégia

O invariante triplo do subenlace Borromeano continua sendo uma informação genuína e não trivial. Em contrapartida, os invariantes clássicos de Milnor que envolvem (A), nos casos distintos examinados, perdem sua capacidade discriminante porque a indeterminação contém um número de ligação igual a um.

Portanto, calcular formalmente um inteiro para (mu(ijA)) ou (mu(123A)) sem fixar um string link baseado seria enganoso. A estratégia correta passa a ser recuperar:
1. um diagrama orientado de quatro componentes com o eixo;
2. basings e caminhos de whisker;
3. palavras meridianas e longitudinais;
4. a expansão de Magnus antes de fechar o string link.

## 5. Limites e classificação

- O valor absoluto do invariante triplo do subenlace Borromeano é um.
- Os triplos com o eixo têm indeterminação um.
- O índice de quatro componentes distintos tem indeterminação um.
- Nenhum inteiro baseado envolvendo o eixo foi calculado.
- O tipo isotópico completo do enlace quociente continua em aberto.

## Fontes

- Jean-Baptiste Meilhan, [*Linking number and Milnor invariants*, arXiv:1812.03319](https://arxiv.org/abs/1812.03319), Exemplo 3.6 e discussão da indeterminação dos invariantes de Milnor.
- Certificado interno de entrada: Etapa 366, matriz integral de ligações.

## Reprodutibilidade

- Script: `scripts/borromean_stage367_milnor_indeterminacy_audit.py`
- Certificado: `certificados/borromean_stage367_milnor_indeterminacy_audit.json`
- Workflow: `.github/workflows/borromean-stage367.yml`

**Classificação:** auditoria exata das indeterminações; valor absoluto do invariante Borromeano confirmado por literatura; invariantes inteiros baseados envolvendo o eixo não calculados.

## Verificação CI

A execução [49501856157](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49501856157) terminou com `success`. O certificado foi gerado, commitado e relido do branch `main`; as indeterminações calculadas são 0 para o subenlace Borromeano, 1 para os três índices que envolvem o eixo e 1 para o índice de quatro componentes distintos.
