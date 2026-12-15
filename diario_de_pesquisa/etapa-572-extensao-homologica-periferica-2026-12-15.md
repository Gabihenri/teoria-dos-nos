# Etapa 572 — extensão homológica periférica das três correções — 15/12/2026

## Objetivo

Verificar se as três correções cíclicas assinadas da Etapa 412 enfrentam uma obstrução já no nível da homologia dos três toros periféricos, antes de tentar levantar a ação a palavras baseadas do grupo fundamental.

## Dados de entrada

- Etapa 412: três marcações cíclicas corrigidas, com uma reversão de orientação de componente em cada marcação.
- Etapa 451: auditoria cruzada dos três toros, bases integrais e normalizações simultâneas dos pares meridiano-longitude.
- Etapa 571: matrizes das três ações assinadas em H1, reproduzidas sem alteração.

Convenção: base ordenada
\[
(\mu_1,\mu_2,\mu_3,\lambda_1,\lambda_2,\lambda_3),
\]
com forma de interseção
\[
J=\begin{pmatrix}0&I_3\\-I_3&0\end{pmatrix},
\]
compatível com \(\langle\mu_i,\lambda_i\rangle=+1\).

## Condição necessária

Uma aplicação entre toros orientados que reverte a orientação do meridiano de um componente também deve reverter a orientação da longitude correspondente para preservar o pareamento de interseção. Se F é a matriz assinada cíclica na homologia meridiana, a extensão formal aos seis geradores periféricos é
\[
A=\operatorname{diag}(F,F).
\]
O teste necessário é
\[
A^{T}JA=J.
\]

## Resultado

As três marcações foram verificadas:

| Marcação | Sinais cíclicos | Preserva J? | det(A) |
|---|---|---:|---:|
| 1 | (+,−,−) | Sim | +1 |
| 2 | (−,+,−) | Sim | +1 |
| 3 | (−,−,+) | Sim | +1 |

Em todos os casos:
- a ação meridiana coincide exatamente com a matriz registrada na Etapa 571, após converter a lista de imagens para a convenção de colunas;
- a extensão que aplica os mesmos sinais às longitudes preserva a forma de interseção;
- não aparece obstrução na homologia periférica.

CI aprovada: execução **49632657520**, job verify, success. A primeira execução desta etapa falhou por uma transposição incorreta na leitura da convenção matricial; a convenção foi corrigida e a execução seguinte passou. O certificado final foi gerado pelo próprio verificador.

## Interpretação e limites

O resultado é negativo para uma obstrução homológica: as três correções admitem extensões formais compatíveis com as formas de interseção dos toros.

Isso não constrói imagens de palavras longitudinais baseadas, não fornece automorfismo do grupo de Borromean e não prova que qualquer das matrizes seja realizada por homeomorfismo do exterior. Trata-se apenas de uma condição necessária satisfeita.

A Etapa 571 permanece sem candidatos não abelianos na classe limitada pesquisada. Portanto, a dificuldade restante está no levantamento para palavras baseadas e na compatibilidade exata com os relatores, não no pareamento integral de interseção periférica.

## Próxima etapa

Etapa 573: usar os conjugadores simultâneos e certificados de relatores das Etapas 448–450 para formular o transporte das seis palavras periféricas sob cada correção assinada. Separar cuidadosamente:
1. compatibilidade das classes em H1 dos toros;
2. igualdade/conjugação de palavras no grupo apresentado;
3. existência de um automorfismo global que realize simultaneamente as três restrições periféricas.

Falha em uma busca limitada continuará sendo inconclusiva, salvo se houver certificado algébrico de obstrução.

## Homologação

- Verificador: scripts/borromean_stage572_peripheral_homology_extension.py.
- Certificado: certificados/borromean_stage572_peripheral_homology_extension.json.
- Workflow: .github/workflows/borromean-stage572-peripheral-homology-extension.yml.
- CI corrigida: run 49632657520, job verify, success.
