# Etapa 110 — Semântica da orientação e da rotina rotate no kht++ — 14/12/2026

## 1. Fontes e versão examinada

Repositório oficial do kht++: https://github.com/cbz20/khtpp

Commit de código examinado: \`a8be0afe9d8e80396449eeb891930b62f47a0cf8\`.

Arquivos:
- \`docs/Input.md\`;
- \`sources/headers/Tangles.h\`;
- \`sources/modules/Tangles.cpp\`;
- \`sources/modules/Cob.cpp\`.

O hash do commit é identificável, mas não foi demonstrado nesta etapa que corresponda exatamente ao binário v0.1-18-g2cfd40e registrado no atlas. Portanto, as conclusões de código são atribuídas ao commit examinado, não automaticamente ao binário histórico do atlas.

## 2. Semântica inequívoca de top orientation

A documentação \`docs/Input.md\` especifica:
- os extremos superiores são ordenados da esquerda para a direita;
- \`1\` significa que a corda aponta para cima (\(\uparrow\));
- \`0\` significa que aponta para baixo (\(\downarrow\)).

A estrutura \`Cut\` em \`Tangles.h\` confirma a convenção:
\[
1=\uparrow,\qquad 0=\downarrow.
\]

Assim, os dados do atlas:
- \(T_{4_1}\): \((1,0)\), significam duas cordas superiores, a primeira orientada para cima e a segunda para baixo;
- \(T_b\): \((1,1)\), significam duas cordas superiores, ambas orientadas para cima.

Esses pares não codificam permutação dos quatro punctures, rótulo de endpoint, strong inversion nem classe de mapeamento da rotação de §7.8.

## 3. Semântica da palavra de Morse

A documentação define uma palavra de slices lida de cima para baixo:
- \(x_i\), \(y_i\): cruzamentos;
- \(l_i\), \(r_i\): caps;
- \(u_i\): cups.

O índice \(i\) é o índice da corda mais à esquerda envolvida no slice, contado da esquerda a partir de zero. Em \`Tangles.cpp\`, cruzamentos trocam as entradas \(i\) e \(i+1\) do vetor de orientações; caps inserem duas entradas; cups removem duas entradas após verificar compatibilidade de orientação (ou corrigir orientação quando permitido).

Logo, o índice \(i\) é local à seção horizontal corrente da apresentação de Morse. Não é um rótulo global fixo de endpoint da esfera de Conway. Para transportar um endpoint através da palavra, é necessário acompanhar sucessivamente as seções/cuts.

## 4. O que faz literalmente \`Arcs::rotate(top)\`

No commit examinado, \`sources/modules/Cob.cpp\` contém:

\`\`\`cpp
void Arcs::rotate ( const TE &top ){
     TE temp;
     for ( std::size_t i = 0; 2*i+1 < top ; ++i ) {
          temp = arcs[i];
          arcs[i] = arcs[top-1-i];
          arcs[top-1-i] = temp;
     };
     for (auto &a : arcs ){
          if ( a < top ) {
               a = top - 1 - a;
          };
     };
};
\`\`\`

Seja \(\rho\) a permutação dos índices:
\[
\rho(i)=
\begin{cases}
top-1-i,&0\le i<top,\\
i,&i\ge top.
\end{cases}
\]
A rotina reordena as entradas do vetor e relabela os parceiros pela mesma involução \(\rho\). Se \(\alpha\) é a involução de pareamento codificada por \`arcs\`, o resultado é a conjugação
\[
\alpha'=\rho\circ\alpha\circ\rho^{-1}.
\]

Como \(\rho^{-1}=\rho\), trata-se de uma mudança combinatória de rótulos/ordem dos endpoints do objeto de arcos, restrita ao bloco inicial de tamanho \`top\`.

O nome \`rotate\` não basta para interpretá-la como rotação espacial de \(90^\circ\) de um tangle. A rotina atua em um objeto combinatório de arcos e não recebe eixo geométrico, Conway sphere marcada, puncture especial ou base de slopes. Isso confirma que não podemos usar essa função, isoladamente, como a rotação de §7.8 de KWZ24.

## 5. Consequências para a reconstrução

1. Os pares de orientação do atlas agora têm interpretação definitiva: setas das cordas no topo, da esquerda para a direita.
2. A palavra kht++ deve ser lida como uma sequência de seções horizontais; índices são locais a cada seção.
3. Para obter a bijeção entre endpoints externos, é necessário reconstruir o transporte ao longo de todos os slices e identificar quais endpoints são os quatro pontos da fronteira do tangle.
4. Mesmo a bijeção externa não fornece, por si só, a classe no grupo de mapeamentos apontado; ainda precisamos da marcação dos arcos e do puncture especial.
5. A função \`Arcs::rotate\` não resolve a identificação da rotação espacial de KWZ24 §7.8.

## 6. Resultados classificados

- **Demonstrado pela documentação:** significado de 0/1 e ordenação esquerda-direita dos extremos superiores.
- **Demonstrado pelo código:** índices dos slices são locais à seção corrente e operações alteram o vetor de cortes.
- **Demonstrado pelo código no commit examinado:** \`Arcs::rotate(top)\` implementa conjugação do pareamento por reversão do bloco inicial de índices.
- **Não demonstrado:** equivalência entre esse commit e o binário v0.1-18-g2cfd40e do atlas.
- **Não determinado:** rotação geométrica e classe modular efetivas em KWZ24 §7.8.
- **Sem alegação de novidade.**

## 7. Próxima tarefa técnica

Construir um rastreador independente da palavra de Morse que:
- inicialize os extremos superiores com rótulos;
- atualize rótulos/pareamentos em cada slice \(x,y,l,r,u\);
- identifique os extremos inferiores e componentes;
- valide o resultado com os diagramas SVG do atlas, caso os arquivos possam ser obtidos e inspecionados.

Somente depois disso comparar os quatro endpoints externos com a decomposição geométrica de \(T_b\).
