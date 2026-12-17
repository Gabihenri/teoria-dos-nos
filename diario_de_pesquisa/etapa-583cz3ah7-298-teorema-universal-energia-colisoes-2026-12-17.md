# Etapa 583-CZ.3-AH.7.298 — auditoria da desigualdade de energia e censo C4 em 4×4

**Data:** 17/12/2026  
**Branch:** \`main\`

## 1. Auditoria do argumento universal

A tentativa inicial de provar universalmente
\[
2E\geq3\Delta
\]
usava a afirmação de que, se \(\Phi(S)=\Phi(T)\), então \(S\cup T\) seria uma terceira subfamília distinta na mesma fibra. Isso é falso quando \(S\subset T\) ou \(T\subset S\): nesse caso a união de índices coincide com um dos dois.

O contraexemplo mínimo com geradores não vazios é
\[
B_1=\{1\},\qquad B_2=\{1,2\}.
\]
As fibras da aplicação de união têm tamanhos
\[
(1,1,2).
\]
Logo
\[
\mu=3,\quad \Delta=4-3=1,\quad E=1,
\]
e
\[
2E-3\Delta=2-3=-1.
\]
Portanto, a desigualdade **não é universal**.

## 2. Identidade algébrica correta

Para qualquer aplicação de união, se \(n_Y=|\Phi^{-1}(Y)|\), então
\[
\Delta=2^m-\mu=\sum_Y(n_Y-1)
\]
e
\[
E=\sum_Y\binom{n_Y}{2}.
\]
Segue a identidade exata
\[
\boxed{2E-3\Delta=\sum_Y(n_Y-1)(n_Y-3).}
\]

Essa identidade é válida sem hipóteses adicionais, mas não fixa o sinal: uma fibra de tamanho 2 contribui \(-1\), enquanto uma fibra de tamanho \(n\geq4\) contribui positivamente. Fibra de tamanho 3 contribui zero.

Assim, a desigualdade auxiliar depende de um balanço global entre fibras duplas e fibras maiores. A prova inicialmente proposta não controla esse balanço.

## 3. Censo ordenado 4×4 sob C4

Para procurar uma estrutura que compense as fibras duplas, enumeramos todas as famílias **ordenadas** de quatro geradores não vazios sobre universo de quatro elementos. Cada gerador pode ser qualquer um dos 15 subconjuntos não vazios; o espaço bruto tem
\[
15^4=50.625
\]
famílias.

Retendo cobertura, conectividade do grafo de sobreposição e presença de \(C_4\), obtivemos:

| Quantidade | Resultado |
|---|---:|
| Famílias ordenadas candidatas | 50.625 |
| Conectadas, cobridoras e com \(C_4\) | 30.613 |
| Violações de \(2E\geq3\Delta\) | **0** |
| Casos de igualdade | 144 |
| Menor valor de \(2E-3\Delta\) | 0 |

Uma testemunha de igualdade tem máscaras
\[
(3,3,5,9),
\]
com tamanhos de fibras \((1,3,1,3,1,3,1,3)\), déficit \(\Delta=8\) e energia \(E=12\).

O censo 4×4 não é o censo de famílias não ordenadas da AH.7.293: aqui geradores repetidos e posições ordenadas são preservados, pois a aplicação \(\Phi\) depende dos índices.

## 4. Situação da conjectura auxiliar

Os censos completos anteriores em 5×5 e 6×6 encontraram zero violações para famílias conectadas, cobridoras e com \(C_4\). O novo censo ordenado 4×4 também não encontra violações.

Isso sustenta, mas não prova, a conjectura restrita:
\[
\boxed{
\text{conectividade + cobertura + }C_4>0
\Longrightarrow 2E\geq3(2^m-\mu).
}
\]
O contraexemplo universal não satisfaz a condição \(C_4\), portanto não refuta essa versão restrita.

A conjectura principal
\[
\mu\leq2^{m-1}
\]
permanece independente e em aberto. Mesmo uma prova da desigualdade de energia precisaria de uma estimativa adicional para produzir uma cota inferior absoluta sobre o déficit.

## 5. Implementação e testes

- \`scripts/verify_stage583cz3ah7_298_universal_collision_energy.py\`
- \`scripts/tests/test_stage583cz3ah7_298_universal_collision_energy.py\`
- \`.github/workflows/verify-stage583cz3ah7-298.yml\`

O verificador:
1. confirma a identidade \(2E-3\Delta=\sum_Y(n_Y-1)(n_Y-3)\) em 354 mapas pequenos;
2. reproduz o contraexemplo universal com fibra dupla;
3. enumera as 50.625 famílias ordenadas 4×4;
4. confirma as 30.613 famílias conectadas, cobridoras e com \(C_4\), as 144 igualdades e nenhuma violação.

## 6. Estado científico corrigido

**Provado:** identidade algébrica geral para \(2E-3\Delta\).

**Refutado:** desigualdade universal \(2E\geq3\Delta\), por contraexemplo com fibras \((1,1,2)\).

**Evidência computacional:** desigualdade restrita sobreviveu aos censos 4×4 ordenado, 5×5 e 6×6 sob as condições estruturais registradas.

**Conjectura auxiliar ainda aberta:** desigualdade de energia para famílias conectadas, cobridoras e com \(C_4\), em dimensão arbitrária.

**Conjectura principal ainda aberta:** \(\mu\leq2^{m-1}\) para famílias conectadas, cobridoras e com \(C_4\).

## 7. CI e homologação

A execução [\`50017565878\`](https://github.com/Gabihenri/teoria-dos-nos/actions/runs/50017565878) terminou com sucesso. O verificador reproduziu o contraexemplo universal, a identidade algébrica e o censo ordenado 4×4; os quatro testes unitários foram aprovados. A CI homologa os cálculos finitos, não a conjectura restrita em dimensão arbitrária.
