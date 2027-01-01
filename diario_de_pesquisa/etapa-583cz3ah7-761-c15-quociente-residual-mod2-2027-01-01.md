# AH.7.761-C15 — quociente residual módulo 2

**Data:** 2027-01-01  
**Estado:** verificador e CI criados; execução pe

AH.7.761-C15: homologada por CI dedicada corrigida (run `53127058557`; job `verify` e etapa `Verify residual kernel mod-2 quotient` concluídos com sucesso). As duas execuções anteriores falharam por referências incorretas ao módulo importado e foram corrigidas.ndente.

## Resultado estrutural

Nas apresentações codificadas das AH.751–AH.754, o núcleo residual central é
\[
C_0=\{(F,U): U|_W=I,\ F|_W=0\},
\]
com \(W\leq\mathbb F_2^2\) gerado pelas componentes livres das classes
de quadrados. A redução módulo 2 fornece:

- Se \(\dim W=1\), há duas reduções possíveis para \(U\) e quatro
  matrizes \(F\), logo a imagem residual tem ordem 8 e é isomorfa a
  \(C_2^3\). O núcleo da redução é \(\Gamma(2)\), embutido com \(F=0\).
  Portanto \(C_0/\Gamma(2)\cong C_2^3\).
- Se \(\dim W=2\), necessariamente \(U\equiv I\pmod2\) e \(F=0\);
  assim \(C_0=\Gamma(2)\) e a imagem módulo 2 é trivial.

A verificação cobre M1–M3 para k=1,…,8.

## Significado para a extensão

O quociente módulo 2 reduz parte da estrutura de \(C_0\) a um grupo
finito, mas não elimina o subgrupo infinito \(\Gamma(2)\). Logo, a
extensão integral \(1\to C_0\to E/H\to G\to1\) não pode ser
decidida apenas pela imagem residual finita. É necessário estudar também
a ação de \(G\) sobre \(\Gamma(2)\) e as equações de levantamento
nesse subgrupo.

## Limites

Esta etapa classifica a redução de \(C_0\), não a extensão \(E/H\),
não a cisão da extensão original e não a topologia da colagem C15.

Verificador: `verificadores/ah7761_c15_residual_kernel_mod2_quotient.py`.
Workflow: `.github/workflows/ah7761-c15-residual-kernel-mod2-quotient.yml`.
