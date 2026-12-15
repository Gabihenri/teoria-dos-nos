# Etapa 303 — Matrizes integrais, relações de D8 e homologia — 15/12/2026

## Objetivo
Construir matrizes integrais explícitas para a ação dos geradores do grupo combinatório \(D_8\) em \(C_0,C_1,C_2\), verificar as relações matriciais e calcular a homologia integral da superfície da cúspide strand.

## Bases
- \(C_0\): 12 vértices globais, em ordem crescente.
- \(C_1\): 36 órbitas de arestas \(e01,\ldots,e36\), com orientação canônica do menor para o maior vértice global.
- \(C_2\): 24 triângulos da cúspide, na ordem das chaves usadas pelo script, com orientação coerente \(face\_sign\).

O certificado JSON contém as matrizes esparsas completas dos geradores \(r\) (índice 6) e \(s\) (índice 2), com entradas indexadas por linha, coluna e coeficiente inteiro.

## Relações matriciais
Verificadas como identidades integrais em cada grau:
\[
R^4=I,\qquad S^2=I,\qquad SRS=R^{-1}.
\]
Também foram verificadas, para os oito automorfismos, as compatibilidades com as fronteiras:
\[
\partial_1F_1=F_0\partial_1,\qquad
\partial_2F_2=F_1\partial_2.
\]

## Homologia integral
A matriz \(\partial_1\) tem dimensão \(12\times36\) e posto 11. Sua forma normal de Smith tem onze fatores não nulos iguais a 1.

Para calcular \(H_1\), escolheu-se uma árvore geradora com 11 arestas. A projeção de \(\ker\partial_1\) nas 25 coordenadas das arestas não pertencentes à árvore identifica esse núcleo integralmente com \(\mathbb Z^{25}\). A matriz de \(\partial_2\), projetada nessa base, tem posto 23 e 23 fatores não nulos iguais a 1 na forma normal de Smith. Isso elimina torsão no quociente.

Resultado:
\[
\boxed{H_0\cong\mathbb Z,\quad H_1\cong\mathbb Z^2,\quad H_2\cong\mathbb Z.}
\]
A característica de Euler é \(12-36+24=0\). A homologia integral confirma a superfície de tipo toro, sem torsão.

## Reprodutibilidade e CI
Verificador: `scripts/borromean_semisimplicial_integral_homology.py`.

Workflow [49474226789](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49474226789): success. Log confirma as relações matriciais, compatibilidade das oito ações com as fronteiras, postos 11 e 23, fatores de Smith unitários e os três grupos de homologia.

## Limites
A identificação é para a superfície periférica triangulada e sua base combinatória. Não nomeia os ciclos como meridianos de Meilhan, nem prova realização por isometrias hiperbólicas ou isotopias ambiente marcadas.

## Próxima etapa
Etapa 304: calcular a ação induzida de \(D_8\) sobre \(H_0,H_1,H_2\) a partir das matrizes integrais completas, obter a representação explícita em \(H_1\) pela redução na base de ciclos e comparar, por certificado, com a matriz periférica já calculada em etapas anteriores.
