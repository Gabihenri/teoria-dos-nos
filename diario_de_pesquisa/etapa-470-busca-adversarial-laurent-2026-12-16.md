# Etapa 470 — busca por mutação de palavras adversariais — 16/12/2026

## Objetivo

Partir de palavras aleatórias e procurar, por mutações locais, exemplos que aumentem o suporte Laurent por estado e o tamanho dos coeficientes.

## Protocolo

- semente fixa: \`20261216\`;
- larguras 2, 3 e 4 fios;
- comprimentos 32, 24 e 16;
- 60 a 80 mutações por configuração;
- uma mutação altera o gerador ou o sinal de uma única letra;
- uma mutação é aceita somente se melhora estritamente a pontuação lexicográfica.

A pontuação prioriza: suporte máximo por estado, tamanho em bits do coeficiente, suporte total e número de estados vivos. Os melhores exemplos completos e seus rastros de melhoria são armazenados no certificado.

## Verificação e limites

Os polinômios das palavras finais são comparados exatamente com a DP SymPy. A busca é gulosa e não certifica máximo global; resultados são testemunhas finitas, não cotas de pior caso.

## Próxima etapa — 471

Estudar as palavras encontradas, procurar padrões estruturais e testar se as maiores pontuações persistem sob aumento do comprimento e mudanças de semente.

**Status:** aguardando CI.
