# Critério necessário de fronteira orientada para G2

**Data:** 17/12/2026  
**Escopo:** formalizar o significado matemático do teste computacional `boundary_orientation_signature`.  
**Status:** lema elementar demonstrado; aplicação à figura G2 pendente da transcrição.

## 1. Modelo

Seja (D) um disco orientado e (Tsubset D) um tangle orientado, transversal à fronteira em quatro pontos distintos (p_1,p_2,p_3,p_4), listados na ordem cíclica positiva. Em cada porto (p_i), a orientação do ramo incidente determina um dos dois tipos:

- **entrada:** o arco orientado termina em (p_i), vindo do interior;
- **saída:** o arco orientado começa em (p_i), partindo do porto para o interior.

Defina a assinatura
[
partial_{!o}(T)=((p_1,epsilon_1),(p_2,epsilon_2),(p_3,epsilon_3),(p_4,epsilon_4)),
quad epsilon_iin{mathrm{in},mathrm{out}}.
]

## 2. Lema — invariância necessária

Se (T_0,T_1subset D) são tangles orientados relacionados por uma isotopia ambiente de (D) **relativamente à fronteira** (isto é, cada ponto de (partial D) permanece fixo durante a isotopia), então
[
partial_{!o}(T_0)=partial_{!o}(T_1).
]

### Demonstração

Seja (H_t:D	o D) a isotopia, com (H_0=mathrm{id}) e (H_t|_{partial D}=mathrm{id}) para todo (t). Como a isotopia transporta cada ramo orientado continuamente e fixa cada porto, o extremo de cada ramo que toca (p_i) continua sendo o mesmo extremo: início ou término. Portanto, em cada porto, o tipo entrada/saída é preservado. Como os próprios pontos da fronteira ficam fixos, sua ordem cíclica e seus rótulos também permanecem. Logo as quatro entradas da assinatura coincidem. (square)

## 3. Consequência e limite

A igualdade de assinaturas é uma **condição necessária** para isotopia orientada rel (partial D). Não é suficiente: tangles com a mesma assinatura podem ter cruzamentos, enlaçamentos ou classes de isotopia distintas no interior do disco.

Assim:
- assinaturas diferentes **refutam** a alegação de isotopia relativa à fronteira para a transcrição considerada;
- assinaturas iguais apenas deixam a alegação **não refutada por este teste**.

O teste não verifica planaridade, não detecta movimentos R1/R2/R3 e não substitui uma sequência explícita de movimentos.

## 4. Relação com a auditoria G2

O script `scripts/verify_oriented_tangle_transcription.py` implementa a comparação de assinatura e da ordem cíclica dos portos. A CI `50146276642` aprovou 12 testes no commit `4391595e`.

Ainda falta transcrever, diretamente das figuras de Carmi–Cohen, os tangles anterior e posterior a cada movimento de G2. Nenhum dado de cruzamento ou porto deve ser inferido apenas para fazer o teste passar.

## Referência primária

Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, §5.6, G2, pp. 45–46: https://arxiv.org/abs/2606.22410.
