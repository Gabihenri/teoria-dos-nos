# Etapa 294 — Derivação tridimensional da conjugação de Wirtinger — 15/12/2026

## Objetivo
Derivar a associação entre expoente de conjugação e rotação local usando meridianos positivos em uma bola de cruzamento orientada, eliminando a calibração arbitrária da Etapa 291.

## Convenções geométricas
Trabalhamos em uma bola orientada de R³, com orientação ambiente dx∧dy∧dz. O plano de projeção é orientado pela normal voltada para o leitor, +e_z. Para uma tangente orientada t_O do ramo superior, n_O é a normal positiva no plano tal que (t_O,n_O) tem a orientação escolhida do plano.

O lado do ramo inferior de onde n_O aponta é source; o lado para o qual n_O aponta é target. Um meridiano positivo é a fronteira de um pequeno disco normal D, orientado de modo que (tangente orientada da componente, orientação de D) coincida com a orientação ambiente. Os caminhos de acesso aos meridianos são escolhidos pelo mesmo colar superior.

## Relação no disco de cruzamento
O disco de cruzamento, empurrado para o colar superior, fornece a palavra de fronteira
m_target^-1 m_O^-1 m_source m_O.
Logo m_target=m_O^-1 m_source m_O. Esta é a relação local para os meridianos positivos e os caminhos de acesso comuns escolhidos. A forma da palavra depende das convenções, que foram fixadas antes da leitura do expoente.

## Passagem para entrada/saída orientadas
Se t_U aponta no sentido de n_O, o ramo percorre source → target. Assim m_in=m_source e m_out=m_target, de modo que
m_out=m_O^-1 m_in m_O, epsilon=-1.

Se t_U aponta no sentido oposto a n_O, o percurso é target → source. Então m_in=m_target e m_out=m_source; rearranjando a mesma relação:
m_out=m_O m_in m_O^-1, epsilon=+1.

Como n_O é a normal positiva de t_O no plano, <t_U,n_O>=p det(t_O,t_U), onde p=+1 para a orientação do plano voltada ao leitor e p=-1 para a oposta. Portanto
epsilon=-p sign(det(t_O,t_U)).

## Consequência para os quatro darts
Na convenção da Etapa 289, bit 1 é (U_in,O_out,U_out,O_in) e bit 0 é (U_in,O_in,U_out,O_out). A ordem bit 1 ocorre quando p det(t_O,t_U)>0, que equivale a epsilon=-1. Portanto bit=1 se e somente se epsilon=-1. Isso corrige a calibração provisória da Etapa 291, que associava epsilon=+1 ao bit 1.

## Aplicação às seis relações de Meilhan
O vetor transcrito nas Etapas 287–288 é (+1,+1,+1,-1,-1,-1). Os bits passam a ser (0,0,0,1,1,1), logo a máscara é 56. A máscara espelhada é 7. A seleção 56 corresponde à orientação do plano induzida pela normal voltada ao leitor e à convenção de meridiano positivo da nota 2 de Meilhan.

## Verificação computacional
O script scripts/borromean_local_3d_wirtinger.py enumera as oito combinações de orientação do plano e dos dois ramos. Verifica o determinante, a passagem source/target, as duas relações de conjugação, a ordem cíclica dos darts e as inversões simples/duplas. Reproduz a máscara 56 para o vetor de Meilhan.

## Escopo e limites
**Demonstrado no modelo local:** a fórmula de conjugação e a rotação local sob as convenções de orientação ambiente, projeção, meridiano positivo e caminhos de acesso explicitadas.

**Conclusão marcada para o diagrama de Meilhan:** a calibração correta sob essas convenções seleciona a máscara 56, não 7.

**Não demonstrado:** isotopia ambiente marcada entre o diagrama de Meilhan e a triangulação semissimplicial de Ibarra–Mathews–Purcell; correspondência da cúspide knot-strand com m1, m2 ou m3; sinais de writhe.

## Referências
- J. S. Purcell, Hyperbolic Knot Theory, §15.2.1, Figuras 15.2–15.3 e Teorema 15.16.
- J.-B. Meilhan, Linking number and Milnor invariants, Exemplo 3.6 e nota 2.

## Próximo passo
Construir a correspondência marcada entre os seis cruzamentos/meridianos de Meilhan e os dados geométricos da triangulação, começando pela identificação da componente knot-strand sem usar apenas a posição esquerda/direita/superior do desenho.
