# Etapa 279 — Solução integral explícita da extensão global — 15/12/2026

## 1. Resultado principal

O sistema integral preparado na Etapa 278 foi resolvido exatamente. A solução canônica obtida pelo solver de Gauss–Jordan sobre \(\mathbb Q\), atribuindo zero aos 58 parâmetros livres, já tem todos os coeficientes inteiros.

Assim, foi construída uma cochain integral global \(U\in C^1_{ss}(M;\mathbb Z)\) com:
\[
\delta U=0,\qquad i_s^*U=U_\mu.
\]

A igualdade na fronteira é literal nos 216 geradores de arestas do subcomplexo strand, não apenas igualdade de classes.

## 2. Dados exatos do sistema

- Núcleo semissimplicial: \((f_0,f_1,f_2,f_3)=(128,800,1248,576)\).
- Fronteira strand: \((72,216,144)\).
- Arestas de fronteira fixadas: 216.
- Variáveis livres: 584.
- Equações de cociclo: 1.248.
- Entradas não nulas da matriz: 2.952.
- Posto/solução racional: sistema consistente.
- Parâmetros livres na forma reduzida: 58.
- Denominador comum da solução particular escolhida: 1.
- Resíduo máximo em todas as equações: 0.

A solução é, portanto, integral. A escolha dos parâmetros livres iguais a zero produz um representante explícito, sem necessidade de uma busca adicional em uma rede de soluções inteiras.

## 3. Certificado persistido

O certificado completo está em:
\`certificados/borromean_global_extension_solution.json\`.

Ele contém:
- os 216 valores prescritos nas arestas da fronteira strand;
- os IDs das 584 arestas livres;
- os 584 coeficientes inteiros correspondentes;
- o número de equações e incógnitas;
- o resíduo máximo verificado, igual a zero.

Junto com o script \`scripts/borromean_global_extension_system.py\`, que reconstrói as 1.248 equações a partir do modelo canônico, e \`scripts/borromean_solve_global_extension.py\`, que resolve o sistema com aritmética exata, o arquivo é um certificado reproduzível da cochain.

## 4. Verificação automatizada

A execução do GitHub Actions confirmou:
1. as identidades de faces e \(\partial^2=0\) no núcleo;
2. os números de células do núcleo e da fronteira strand;
3. a aplicação de último vértice bem definida nas órbitas de arestas;
4. \(\delta U_\mu=\delta U_\lambda=0\) nas 144 faces periféricas;
5. o pullback exato nas 36 arestas antigas;
6. as identidades de subdivisão nas 24 faces originais;
7. consistência racional do sistema global;
8. integralidade da solução particular;
9. resíduo exatamente nulo nas 1.248 equações.

O workflow terminou com sucesso. O certificado não se baseia em aritmética de ponto flutuante.

## 5. Consequência matemática

A classe meridiana periférica da cúspide strand não apenas pertence à imagem da restrição em cohomologia (Etapa 273): agora há um representante integral explícito no complexo semissimplicial compacto cujo pullback à fronteira é exatamente o cociclo periférico construído nas Etapas 272 e 277.

Isso fecha o problema de extensão de cochain para a classe meridiana periférica no modelo combinatório atual.

Ainda não se identificou qual meridiano \(m_i\) da apresentação de Wirtinger de Meilhan corresponde à cúspide strand. Portanto, não atribuímos \(U\) a um índice algébrico específico.

## 6. Próxima etapa — Etapa 280

1. Fazer auditoria independente do certificado: reconstruir \(U\) nos 800 geradores, recomputar \(\delta U\) sem depender do solver e verificar a restrição nas 216 arestas.
2. Reduzir e documentar a solução para uma forma mais transparente, identificando valores nulos e não nulos e a dependência da escolha dos 58 parâmetros.
3. Construir a comparação cochain entre o modelo semissimplicial do núcleo e a resolução de Fox/Wirtinger.
4. Só então investigar a identificação do meridiano global com \(m_i\), mantendo em aberto a permutação dos componentes.

## 7. Classificação

**Resultado demonstrado e certificado computacionalmente:** existe uma cochain integral global \(U\) com \(\delta U=0\) e restrição literal \(i_s^*U=U_\mu\).

**Pendente:** comparação explícita com a resolução de Fox e identificação do índice \(m_i\) associado à strand cusp.
