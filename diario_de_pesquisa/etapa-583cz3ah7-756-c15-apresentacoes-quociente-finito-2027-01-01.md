# AH.7.756-C15 — apresentações explícitas do quociente finito

**Data:** 2027-01-01  
**Estado:** homologada por CI dedicada (run `53126081781`; job `verify` e etapa `Verify quotient presentations` concluídos com sucesso).

A AH.755 mostrou que o quociente finito G precisa ser estudado por
geradores e relações antes de testar a cisão da extensão total.
Nesta etapa, foram construídas buscas exaustivas dentro dos grupos
de pares (A,B) da AH.751 para encontrar geradores com relações
conhecidas e verificar que geram todo G.

## Apresentações certificadas pelo verificador

- Quando |G|=24, procura-se s,t com |s|=2, |t|=3,
  |st|=4 e <s,t>=G. Isso certifica a apresentação
  S₄=<s,t | s²=t³=(st)⁴=1>.
- Quando |G|=8, procura-se r,s com |r|=4, |s|=2,
  srs=r⁻¹ e <r,s>=G. Isso certifica
  D₈=<r,s | r⁴=s²=1, srs=r⁻¹>.

A busca verifica diretamente as relações e o fecho gerado no grupo
finito calculado, para M1–M3 e k=1,…,8.

## Limite lógico

Estas são apresentações do quociente G, não apresentações dos
levantamentos dentro de Aut(N_v). Ainda é necessário escolher
levantamentos integrais dos geradores e calcular se as relações
se realizam exatamente ou apenas até elementos de K. Portanto,
a cisão da extensão final continua não decidida.

Verificador: `verificadores/ah7756_c15_quotient_presentations.py`.
Workflow: `.github/workflows/ah7756-c15-quotient-presentations.yml`.
