# AH.7.632 — execução da suíte R3 e integração de CI dedicada

**Data:** 17/12/2026  
**Base:** AH.7.628–631.

## 1. Objetivo

Executar de fato os testes do verificador de embeddings planares R3, incluindo a derivação da ordem de crossings e o cálculo dos sinais orientados. As etapas anteriores tinham publicado testes, mas ainda não havia execução confirmada da suíte específica.

## 2. Workflow dedicado

Foi criado:

`.github/workflows/verify-r3-planar-embedding.yml`

O workflow:
- dispara em `push` e `pull_request` quando mudam o verificador, seus testes ou o próprio workflow;
- permite execução manual por `workflow_dispatch`;
- usa Python 3.12;
- compila os dois arquivos com `py_compile`;
- executa `python -m unittest discover -s tests -p 'test_verify_r3_planar_embedding.py' -v`.

Commit do workflow: `c1d68bb50967b16ccb53954a5a2272a6b1022efd`.

## 3. Resultado observado

Execução GitHub Actions: **50201172477**, workflow **Verify oriented R3 embedding**, run number 1.

Job `verify-r3`:
- checkout: success;
- setup Python: success;
- compilação do verificador e testes: success;
- execução da suíte orientada R3: success;
- conclusão do job: **success**.

A suíte contém 12 métodos de teste:
1. fixture planar antes/depois;
2. ordem de crossings derivada dos caminhos;
3. sinais determinantes positivos na fixture;
4. reversão de uma strand;
5. espelhamento da rotação;
6. reversão de duas strands;
7. reversão de três strands;
8. troca over/under;
9. rejeição de rotação não planar;
10. rejeição de rótulo de strand incompatível;
11. rejeição de estado sem mudança de incidência;
12. rejeição de strand desconectada.

## 4. Alcance da aprovação

A aprovação comprova que, no ambiente do workflow, o código compila e os 12 testes passam para a fixture e os casos adversariais implementados.

Não comprova:
- que a fixture é a transcrição dos painéis G2;
- que os dados de rotação de uma figura real foram identificados corretamente;
- que a ordem de alturas é recuperada da sombra;
- que o disco local não contém arcos/crossings adicionais;
- isotopia geométrica relativa à fronteira;
- classificação de todas as variantes orientadas de R3.

A interpretação das rotações dos crossings como anti-horárias permanece uma convenção de entrada do certificado, não algo inferido da imagem.

## 5. Veredito

**CI específica do verificador R3 aprovada.** A implementação AH.7.630–631 passou pelos 12 testes presentes na suíte. O resultado é uma validação computacional da fixture e dos testes especificados, não uma homologação geométrica de G2.

Próxima etapa sugerida: AH.7.633 — auditoria matemática independente da regra de sinal por rotação cíclica, com enumeração exaustiva das ordens alternadas dos quatro darts e comparação com determinantes em coordenadas explícitas.
