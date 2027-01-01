# AH.7.727-C15 — obstrução à conjugação integral com origem fixa entre M1 e M2

**Data:** 2027-01-01  
**Estado:** identidade algébrica exata registrada; CI dedicada ainda aguardando execução.

## Pergunta

Existe uma matriz unimodular inteira P que conjugue os dados afins M1 e M2 preservando a origem, isto é,
\[
PH_1=H_2P,\qquad Pa_1=a_2?
\]
Aqui “preservando a origem” significa que não se permite uma translação adicional no toro.

## Resolução do sistema

Resolvendo as equações lineares sobre Q, a família completa de soluções é
\[
P=\begin{pmatrix}
-2v&2r-2w&0&0\\
1-s&-t+3u&1&u\\
3v&3w&0&r\\
s&t&0&0
\end{pmatrix}.
\]
A integridade de P força os parâmetros correspondentes a x_8 e x_9 a serem múltiplos de 3; u,v,w,r,s,t são inteiros. O determinante simplifica-se exatamente para
\[
\det(P)=-2r(rs-sw+tv).
\]
Logo, todo P inteiro que satisfaz simultaneamente as duas equações tem determinante par. Em particular, nenhum deles tem determinante ±1.

## Conclusão

**Teorema algébrico restrito:** não existe conjugação linear integral unimodular, com origem fixa e com os levantamentos especificados, entre os modelos M1 e M2.

A identidade do determinante é exata; o verificador percorre uma caixa de parâmetros inteiros para testar a fórmula, mas a conclusão geral decorre da expressão simbólica fatorada, não da amostragem.

## Limites

Isto **não** exclui:
- conjugação afim no toro com translação não nula;
- conjugação M1–M3;
- isomorfismo abstrato entre os grupos;
- equivalência do espaço de colagem C15 a qualquer um desses quocientes.

Também não calcula \(Wh(C_{15})\) nem torção de Whitehead. A restrição “origem fixa” é essencial e deve permanecer explícita.

## Reprodutibilidade

- Verificador: `verificadores/ah7727_c15_m1_m2_origin_preserving_conjugacy_obstruction.py`.
- Workflow: `.github/workflows/ah7727-c15-m1-m2-conjugacy-obstruction.yml`.
- CI: pendente de execução observável.
