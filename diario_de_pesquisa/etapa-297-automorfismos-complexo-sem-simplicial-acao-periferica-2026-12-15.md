# Etapa 297 — Automorfismos do complexo semissimplicial e ação periférica — 15/12/2026

## Objetivo
Determinar, por enumeração exaustiva, os automorfismos combinatórios do complexo de emparelhamento dos oito tetraedros de Ibarra–Mathews–Purcell. Verificar se algum deles move a cúspide knot-strand, permuta as duas cúspides crossing-circle ou mistura os ciclos periféricos.

## Método
Um automorfismo é uma permutação dos oito tetraedros acompanhada por uma permutação local dos quatro vértices em cada tetraedro, compatível com todos os emparelhamentos de faces.
O grafo dual dos tetraedros é conexo. Logo, a imagem do tetraedro 0 e a permutação dos seus quatro vértices determinam, por propagação, no máximo um automorfismo global. Foram examinadas as 8 × 4! = 192 sementes possíveis. A propagação impõe a comutatividade exata com cada mapa de colagem; candidatos inconsistentes são descartados.

O script também induz mapas no link da cúspide knot-strand:
- os 12 vértices são classes de incidências de extremidades, não apenas arestas 3D não orientadas;
- as 36 arestas são órbitas de lados;
- os ciclos integrais mu_s e lambda_s são transportados;
- a ação em H1 é lida pelas cocadeias integrais duais já certificadas, com matriz de períodos identidade.

## Resultado certificado
Foram encontrados exatamente **8 automorfismos combinatórios**.

A partição das cúspides tem tamanhos (4,24,4), na ordenação canônica pelo menor representante:
- a cúspide de 24 triângulos (knot-strand) é preservada pelos 8 automorfismos;
- as duas cúspides de 4 triângulos (crossing circles) são intercambiadas por 4 automorfismos;
- a ação induzida no conjunto das três cúspides tem exatamente duas permutações: identidade e transposição das duas cúspides crossing-circle.

Na base ordenada (mu_s, lambda_s), as únicas matrizes distintas induzidas em H1 da cúspide knot-strand são:
[
I_2=egin{pmatrix}1&0\\0&1\end{pmatrix},
qquad
-I_2=egin{pmatrix}-1&0\\0&-1\end{pmatrix}.
]
Ambas têm determinante +1. Portanto, nesta triangulação, nenhum automorfismo combinatório induz cisalhamento ou mistura entre meridiano e longitude; a ação periférica é identidade ou reversão simultânea dos dois geradores.

## Interpretação e limites
O resultado é mais forte que uma simples comparação de contagens celulares: classifica todos os automorfismos simpliciais compatíveis com as 16 colagens de faces.
Ele mostra que a triangulação distingue a knot-strand cusp das duas crossing-circle cusps e que estas últimas podem ser trocadas por simetrias combinatórias.

Não resolve a correspondência com m1,m2,m3. A cúspide knot-strand permanece fixa sob todo o grupo enumerado, mas os rótulos de Wirtinger não fazem parte do complexo semissimplicial. Tampouco se conclui que todos os automorfismos combinatórios são realizados por simetrias geométricas da estrutura hiperbólica ou do diagrama incorporado.

## Auditoria
A primeira execução do workflow revelou um erro de indexação na verificação das duas cúspides crossing-circle (tentativa de indexar uma lista por outra lista). Corrigida a expressão para selecionar explicitamente os índices, a execução integral passou. A execução aprovada é a run 49472438700.

## Arquivos
- Verificador: scripts/borromean_semisimplicial_automorphisms.py
- Certificado: certificados/borromean_semisimplicial_automorphisms_stage297.json
- Workflow: .github/workflows/python-tests.yml

## Próxima etapa
Etapa 298: identificar o grupo de automorfismos (lei de composição, geradores e estrutura abstrata) e separar o subgrupo que age trivialmente em H1 periférico. Em seguida, verificar se a simetria que troca as crossing-circle cusps preserva ou reverte a orientação das faces truncadas e dos ciclos periféricos. Não interpretar isso ainda como identificação de componentes de Meilhan.
