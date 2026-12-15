# Etapa 410 — igualdade exata dos fechos normais — 15/12/2026

## Resultado principal

A comparação da Etapa 409 contém duas identidades de palavras que, combinadas, fecham as duas inclusões dos fechos normais.

Trabalhamos na base comum ordenada \((g_{665},g_{68},g_{668})\). Sejam \(A,B\) os dois relatores semissimpliciais reduzidos, e \(C_1,C_2\) os dois relatores candidatos após:
\[
x_1\mapsto g_{665},\quad
x_2\mapsto g_{68}^{-1}g_{665},\quad
x_3\mapsto g_{668}^{-1},
\]
seguido da inversão do terceiro gerador candidato. O terceiro relator candidato foi eliminado pela identidade exata da Etapa 408.

Defina
\[
c=g_{665}^{-1}g_{68},\qquad
u=g_{68}^{-1}g_{665}g_{668}.
\]
O verificador reconstrói todas as palavras a partir dos certificados 329, 373, 408 e 409 e confirma, por redução livre, as quatro identidades:

\[
\boxed{C_2=cB^{-1}c^{-1}}
\tag{1}
\]
\[
\boxed{A=uC_2u^{-1}C_1}
\tag{2}
\]
\[
\boxed{C_1=(uc)B(uc)^{-1}A}
\tag{3}
\]
\[
\boxed{B=c^{-1}C_2^{-1}c.}
\tag{4}
\]

As quatro verificações retornam `true`.

## As duas inclusões

De (1) e (3), ambos os relatores candidatos pertencem ao fecho normal semissimplicial:
\[
C_1,C_2\in\langle\!\langle A,B\rangle\!\rangle.
\]
Logo,
\[
\langle\!\langle C_1,C_2\rangle\!\rangle
\subseteq
\langle\!\langle A,B\rangle\!\rangle.
\]

De (2) e (4), ambos os relatores semissimpliciais pertencem ao fecho normal candidato:
\[
A,B\in\langle\!\langle C_1,C_2\rangle\!\rangle.
\]
Logo,
\[
\langle\!\langle A,B\rangle\!\rangle
\subseteq
\langle\!\langle C_1,C_2\rangle\!\rangle.
\]

Portanto:
\[
\boxed{
\langle\!\langle A,B\rangle\!\rangle
=
\langle\!\langle C_1,C_2\rangle\!\rangle
\quad\text{em }F_3.
}
\]

## Conclusão algébrica

Sob a identificação explícita dos geradores na base comum, as duas apresentações definem o mesmo quociente marcado de \(F_3\). Assim, o grupo da apresentação semissimplicial reduzida é isomorfo ao grupo da apresentação do fecho da trança candidata.

Com a Etapa 329, a apresentação semissimplicial já está explicitamente ligada à apresentação de Wirtinger. Logo, a apresentação candidata do fecho da trança representa o mesmo grupo abstrato do enlace Borromeano, sob a marcação certificada.

## Limites topológicos

Este resultado é algébrico e marcado. Ele **não** demonstra:
- isotopia ambiente entre o par geométrico original e o par obtido pelo fecho da trança;
- identificação do eixo candidato com o eixo geométrico original;
- conjugação dos sistemas periféricos completos, incluindo meridianos, longitudes, orientações e convenções de ponto-base.

Essas questões permanecem separadas. A igualdade dos grupos fundamentais, isoladamente, não resolve a equivalência dos pares de enlaces.

## Reprodutibilidade

- Script: `scripts/borromean_stage410_exact_normal_closure_equality.py`.
- Certificado: `certificados/borromean_stage410_exact_normal_closure_equality.json`.
- Workflow: `.github/workflows/borromean-stage410.yml`.
- CI: [49519631718](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/49519631718), conclusão `success`.
- Certificado JSON relido de `main` e parseado com sucesso.

**Classificação:** igualdade exata dos fechos normais no grupo livre sob a marcação especificada; isomorfismo dos grupos apresentados certificado. A equivalência topológica/periférica dos pares ainda não foi demonstrada.
