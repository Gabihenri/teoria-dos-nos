# Etapa 583-CZ.3-AH.7.454 — transcrição independente dos papéis de cruzamento em G2, L=3

**Data:** 17/12/2026  
**Branch:** `research/ah7-454-g2-crossing-role-transcription`  
**Base:** AH.7.453  
**Fonte primária:** Carmi–Cohen, *On trivial Jones–Vassiliev polynomials*, arXiv:2606.22410v1, pp. 45–46 (PDF zero-based 44–45).

## 1. Escopo desta transcrição

A página 45 descreve o movimento local G2 e a página 46 mostra o caso (L=3). Esta etapa avança do ledger de contagem para a identificação dos papéis dos sete cruzamentos iniciais e para a trilha de movimentos. Não atribui ainda a rotação planar, os pares over/under ou um código PD.

## 2. Sete papéis iniciais

Para (L=3), a máquina contém:
- quatro coordenadas de clasp: (y_0,y'_0,y_4,y'_4);
- três cruzamentos residuais: (z_1,z_2,z_3).

A família excepcional tem todos os quatro sinais de clasp iguais a (s) e os três sinais residuais iguais a (s). Assim, o número inicial de cruzamentos é (4+3=7). Os nomes acima são papéis combinatórios lidos da definição da máquina; não são ainda uma identificação geométrica completa dos semiarcos da figura.

## 3. Trilha de movimentos para L=3

Como (L\geq3), os dois cruzamentos residuais terminais são distintos. Na indexação escolhida para este ledger, são (z_1) e (z_3):
1. (R3) desliza (z_1) sobre a strand do seed no extremo esquerdo;
2. (R3) análogo desliza (z_3) no extremo direito;
3. (R1) remove (z_1);
4. (R1) remove (z_3);
5. (R2) insere o par cancelável ((r_s,r_{-s})) dentro do disco do twist residual.

O cruzamento residual central (z_2) sobrevive aos dois (R1). A contagem é, portanto:
[
7\xrightarrow{2R3}7\xrightarrow{2R1}5\xrightarrow{R2}7.
]
A decomposição por papéis fica (4) crossings de clasp mais (3) residuais no estado inicial; após os dois (R1), restam os quatro de clasp e (z_2); após (R2), somam-se os dois novos crossings.

A escolha de chamar os extremos (z_1,z_3) é uma convenção de indexação do nosso ledger. A fonte chama os extremos (z_L,z_R); não fixa, no trecho, uma orientação global do índice (1\to L).

## 4. Auditoria da palavra residual e correção de ambiguidade

A equação textual na p. 45 dá, após reindexação,
[
(s,s,-s)
]
para (L=3). A legenda do desenho final na p. 46 apresenta
[
(-s,s,s).
]
Essas duas listas são reversas uma da outra. Isso é compatível com a possibilidade de os dois desenhos enumerarem a cadeia residual a partir de extremidades opostas. Porém, a fonte não declara explicitamente, no recorte consultado, qual extremo corresponde ao índice 1 em cada representação.

Portanto:
- registramos a relação exata de reversão;
- não chamamos as duas listas de idênticas sob a mesma indexação;
- não usamos essa observação para afirmar isotopia adicional;
- a orientação do eixo residual e a convenção de indexação permanecem abertas.

## 5. Verificação computacional

Artefatos:
- `data/g2_l3_crossing_role_ledger.json`;
- `scripts/verify_g2_l3_crossing_role_ledger.py`;
- `scripts/tests/test_g2_l3_crossing_role_ledger.py`;
- `.github/workflows/verify-g2-l3-crossing-role-ledger.yml`.

O verificador checa os sete papéis iniciais, a distinção dos cruzamentos terminais, a sequência (R3,R3,R1,R1,R2), a contabilidade (7,7,5,7), a sobrevivência de (z_2), os sinais do par (R2) e a relação de reversão entre as duas palavras impressas.

## 6. Limites explícitos

Ainda não foram transcritos:
- os quatro semiarcos em ordem cíclica em cada crossing;
- os pares over/under;
- a conectividade orientada entre cruzamentos e os quatro portos;
- o sistema de rotação planar;
- um código PD independente;
- os discos locais completos dos movimentos.

Assim, a etapa não certifica que o desenho inicial é o shadow de um mapa planar específico nem prova por si só os movimentos (R3/R1/R2) como isotopias no diagrama codificado. A trilha de papéis e contagens é uma transcrição fonte-grounded, não uma reconstrução geométrica completa.

## 7. Próxima etapa — AH.7.455

Fixar uma orientação do disco de plantio e um sentido (z_1\to z_3). A partir da imagem de alta resolução, desenhar cada um dos sete cruzamentos com quatro semiarcos rotulados e registrar a conectividade entre os cruzamentos e os portos. Se algum encontro não permitir decidir qual ramo passa por cima, mantê-lo como variável não determinada. Somente depois da transcrição do shadow e dos dados over/under construir o mapa planar decorado e gerar PD independente.

**CI:** execução GitHub Actions `50191183938` concluída com `success`; verificador principal e seis testes `unittest` passaram.

**Estado epistemológico:** papéis dos cruzamentos e contagem dos movimentos formalizados; ordem cíclica, over/under, shadow completo e PD continuam não certificados.
