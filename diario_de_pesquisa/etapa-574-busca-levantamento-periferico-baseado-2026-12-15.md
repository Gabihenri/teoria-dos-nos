# Etapa 574 — busca limitada de levantamento periférico baseado simultâneo — 15/12/2026

## Objetivo

Testar se alguma das três ações cíclicas assinadas pode ser realizada por um mapa de geradores que:
1. preserva os três relatores e os três relatores sob a aplicação inversa, módulo testemunhas explícitas de van Kampen;
2. transporta simultaneamente os pares meridiano-longitude baseados das três fronteiras;
3. usa um mesmo conjugador de caminho para os dois elementos de cada par periférico.

## Dados concretos

Foram usados os certificados das Etapas 329, 412 e 448–451. A marcação global associa:
- fronteira 1 a m2;
- fronteira 2 a m1;
- fronteira 3 a m3.

As palavras meridianas e longitudinais são as palavras baseadas efetivas dos certificados 448, 449 e 450. As longitudes são as inversas das longitudes preferidas de Wirtinger, conforme a convenção de orientação sintetizada na Etapa 451.

## Classe pesquisada

Mapas da forma
\[
m_i\longmapsto w_i m_{i+1}^{\varepsilon_i}w_i^{-1},
\]
com os três padrões de sinais da Etapa 412.

Orçamentos:
- conjugadores dos geradores: comprimento reduzido máximo 1 (7 opções por gerador);
- 1.029 mapas candidatos no total;
- conjugadores de caminho periférico: comprimento máximo 2 (37 opções);
- conjugadores das células de van Kampen: comprimento máximo 2;
- fatorizações admitidas para cada defeito: no máximo 2 células.

Para cada fronteira, um único conjugador de caminho teve de funcionar simultaneamente para o meridiano e a longitude. Os defeitos dos dois elementos deveriam pertencer ao dicionário explícito de fecho normal. Também exigimos que imagens dos relatores e dos relatores pela aplicação inversa pertencessem ao mesmo dicionário.

## Resultado

| Padrão de sinais | Mapas | Preservam relatores no orçamento | Levantam os três pares |
|---|---:|---:|---:|
| (+,−,−) | 343 | 0 | 0 |
| (−,+,−) | 343 | 0 | 0 |
| (−,−,+) | 343 | 0 | 0 |
| **Total** | **1.029** | **0** | **0** |

O dicionário contém 49.279 palavras livremente reduzidas distintas, cada uma com testemunha de uma ou duas células. A execução não encontrou nenhum mapa que passasse sequer a condição dos relatores no orçamento usado; consequentemente, nenhum chegou ao teste periférico completo.

CI aprovada: run 49633407783, job verify, success. O certificado foi produzido pelo verificador e adicionado ao repositório.

## Interpretação

A busca não detectou levantamento não abeliano para nenhum dos três padrões dentro da classe de mapas examinada.

A condição de transporte periférico foi formulada de maneira mais forte do que na Etapa 573: um único conjugador por toro precisa transportar simultaneamente o meridiano e a longitude, e os defeitos devem possuir testemunhas explícitas de fecho normal.

Entretanto, como nenhuma aplicação passou a condição dos relatores, não se obteve uma obstrução periférica independente. O resultado negativo continua limitado aos raios e ao número de células especificados. Não prova inexistência de automorfismos gerais nem decide o fecho normal completo.

## Próxima etapa

Etapa 575: ampliar apenas um parâmetro de cada vez, começando pelo raio dos conjugadores dos geradores para 2, mas mantendo controlado o custo do teste; comparar os candidatos com as condições periféricas antes de aumentar o orçamento de células. Se a explosão combinatória impedir uma busca direta, desenvolver poda algébrica verificável.

## Homologação

- Verificador: `scripts/borromean_stage574_simultaneous_based_peripheral_lift.py`.
- Certificado: `certificados/borromean_stage574_simultaneous_based_peripheral_lift.json`.
- Workflow: `.github/workflows/borromean-stage574-simultaneous-based-peripheral-lift.yml`.
- CI: run 49633407783, success.
