# Etapa 96 — Estrutura algébrica da soma vertical no kht++ — 14/12/2026

## 1. Fontes de implementação

Foram inspecionados os arquivos públicos do repositório oficial cbz20/khtpp:

- `sources/headers/Complex.h`;
- `sources/modules/Complex.cpp`;
- `sources/headers/tanglesums.h`.

Links:
- https://github.com/cbz20/khtpp/blob/main/sources/headers/Complex.h
- https://github.com/cbz20/khtpp/blob/main/sources/modules/Complex.cpp
- https://github.com/cbz20/khtpp/blob/main/sources/headers/tanglesums.h

## 2. Contrato matemático da operação

A declaração de `Complex<BNObj,BNMor,Coeff>::operator+` em `Complex.h` documenta a operação como produto tensorial entre dois complexos, correspondente à soma vertical de tangles 2–2: empilhar os dois tangles. O argumento `cx2` é o complexo inferior.

O fluxo em `tanglesums.h` confirma a ordem:
1. carregar os dados de curvas de cada somando;
2. convertê-los em complexos de Bar–Natan;
3. calcular `cx1 + cx2`;
4. verificar o complexo;
5. aplicar cancelamentos;
6. verificar novamente e executar a limpeza;
7. converter o resultado para a representação de cadeias/curvas.

## 3. Estrutura da implementação de operator+

Em `Complex.cpp`, a implementação:
- percorre pares de geradores \((obj_T,obj_B)\), um de cada fator;
- cria uma tabela de índices que relaciona o par de geradores aos geradores do complexo total;
- combina as graduações homológica e quântica;
- distingue os casos conforme os idempotentes dos dois geradores;
- quando ambos os idempotentes são não triviais, cria duas cópias com deslocamentos quânticos \(-1\) e \(+1\);
- transporta os diferenciais do fator superior e do inferior por regras próprias, que dependem dos tipos de idempotentes e dos rótulos das morfismos.

Isso confirma que o produto não é a união das multicurvas nem uma simples operação sobre seus slopes. A informação algébrica dos dois fatores participa da construção.

## 4. Consequência para a rotação em KWZ24 §7.8

KWZ24 descreve \(T_b\) como soma de dois exemplares de \(T_{4_1}\), com um deles rotacionado por \(\pi/2\). A implementação de soma vertical, por si só, não executa essa rotação: recebe os dois complexos já preparados e realiza o empilhamento.

Logo, a reprodução da construção exige:
- o complexo do primeiro exemplar com sua marcação;
- o complexo do segundo exemplar após a transformação geométrica correta;
- a identificação compatível das fronteiras e orientações;
- a ordem superior/inferior dos fatores.

A palavra Morse e os vetores de orientação superior, isoladamente, não especificam a identificação da fronteira marcada necessária para formar o segundo complexo rotacionado.

## 5. O que não se pode inferir

A multicurva final de \(T_b\), ou apenas seu suporte de slopes \(\{\infty,4,15/4\}\), não fornece por si só os dois complexos fatoriais nem a marcação usada antes da soma. Não foi demonstrado que a operação seja injetiva, nem que seja possível recuperar os fatores a partir do resultado.

Assim, não tentamos inverter o produto tensorial nem ajustar uma matriz para fazer os slopes coincidirem.

## 6. Resultado e próximos passos

- **Confirmado pela implementação:** a soma vertical é calculada como produto tensorial de complexos, com o segundo fator na posição inferior.
- **Confirmado pela implementação:** o processo de soma não contém a rotação geométrica de \(\pi/2\); os fatores precisam chegar previamente com a marcação adequada.
- **Não determinado:** a transformação de fronteira que produz o complexo do fator rotacionado.
- **Não determinado:** se existe uma descrição explícita dessa transformação nos dados originais KWZ21a ou nos arquivos de entrada usados para a Tabela 2.

Próximo passo recomendado: localizar os arquivos de entrada e os metadados geométricos dos dois somandos usados na produção de \(T_b\), separando a construção do tangle da operação algébrica de soma.

## 7. Classificação

Esta é uma auditoria de implementação e de compatibilidade matemática; não há alegação de novidade.
