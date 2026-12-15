# Etapa 462 — relação de skein do polinômio de Jones — 15/12/2026

## 1. Convenção fixada

Mantemos a convenção das Etapas 459–461:
\[
\langle\bigcirc\rangle=1,\qquad
\delta=-A^2-A^{-2},\qquad
V_L(q)=(-A^3)^{-w(D)}\langle D\rangle,\quad q=A^{-4}.
\]
A resolução orientada \(L_0\) é a suavização que preserva a orientação local dos dois arcos.

Com esta convenção, a relação de skein é
\[
\boxed{q^{-1}V_{L_+}(q)-qV_{L_-}(q)
=(q^{1/2}-q^{-1/2})V_{L_0}(q).}
\]
Atenção: outras referências usam \(t=q^{-1}\), ou a relação equivalente após multiplicar por uma unidade. A fórmula depende da convenção de variável e de qual cruzamento é chamado positivo.

## 2. Dedução direta a partir do colchete

Seja \(D_+\) o diagrama com cruzamento positivo e \(D_-\) o diagrama com o cruzamento invertido. Denotemos por \(D_0\) a resolução orientada e por \(D_\infty\) a outra resolução. Com a convenção da soma de estados:
\[
\langle D_+\rangle=A\langle D_0\rangle+A^{-1}\langle D_\infty\rangle,
\]
\[
\langle D_-\rangle=A^{-1}\langle D_0\rangle+A\langle D_\infty\rangle.
\]
Os writhes são \(w(D_+)=w_0+1\) e \(w(D_-)=w_0-1\), onde \(w_0\) é o writhe comum dos cruzamentos restantes. Multiplicando pelas normalizações:
\[
V_{L_+}=(-A^3)^{-w_0}
(-A^{-2}\langle D_0\rangle-A^{-4}\langle D_\infty\rangle),
\]
\[
V_{L_-}=(-A^3)^{-w_0}
(-A^{2}\langle D_0\rangle-A^{4}\langle D_\infty\rangle).
\]
A combinação \(A^4V_{L_+}-A^{-4}V_{L_-}\) elimina a resolução \(D_\infty\):
\[
A^4V_{L_+}-A^{-4}V_{L_-}
=(A^{-2}-A^2)V_{L_0}.
\]
Substituindo \(q=A^{-4}\), obtemos exatamente
\[
q^{-1}V_{L_+}-qV_{L_-}
=(q^{1/2}-q^{-1/2})V_{L_0}.
\]
A dedução é local e vale para qualquer diagrama orientado admissível; não depende de ser fecho de trança.

## 3. Triplas verificadas

### Trevo positivo

Escolhemos o fecho de \(\sigma_1^3\). A troca de um cruzamento produz o fecho de \(\sigma_1\), que é o nó trivial; a suavização orientada produz o fecho de \(\sigma_1^2\), o Hopf positivo:
\[
V_{L_+}=q+q^3-q^4,\quad V_{L_-}=1,\quad
V_{L_0}=-q^{1/2}-q^{5/2}.
\]
A substituição na relação dá zero exatamente.

### Hopf positivo

Para o fecho de \(\sigma_1^2\), a troca de um cruzamento produz o fecho da trança identidade de dois fios, isto é, o unlink de duas componentes; a suavização produz o nó trivial:
\[
V_{L_+}=-q^{1/2}-q^{5/2},\quad
V_{L_-}=-q^{1/2}-q^{-1/2},\quad V_{L_0}=1.
\]
A relação também é satisfeita exatamente.

### Trevo espelhado

A inversão dos sinais troca também os papéis de \(L_+\) e \(L_-\): o espelho do antigo \(L_-\) passa a ser o novo \(L_+\), e vice-versa. A suavização orientada é espelhada. Assim, a tripla correta para testar a mesma convenção da relação é \((\overline{L_-},\overline{L_+},\overline{L_0})\). A inversão dos sinais fornece:
\[
V_{\bar{3}_1}=q^{-1}+q^{-3}-q^{-4}.
\]
O teste verifica a relação de skein para a tripla espelhada e a identidade \(V_{\bar K}(q)=V_K(q^{-1})\).

## 4. Verificação computacional

O script importa o motor de soma de estados da Etapa 460, calcula os polinômios com SymPy e verifica resíduos exatamente nulos. Os testes cobrem:
- polinômios esperados do trevo e do Hopf;
- nó trivial e unlink de duas componentes;
- as triplas do trevo, Hopf e trevo espelhado;
- compatibilidade com a inversão \(q\mapsto q^{-1}\).

Os testes são exemplos de regressão. A validade geral da relação vem da dedução local na seção 2, não da enumeração de exemplos.

## 5. Referências e auditoria

- V. F. R. Jones, “A polynomial invariant for knots via von Neumann algebras”, *Bulletin of the American Mathematical Society* 12 (1985), 103–111.
- Louis H. Kauffman, “State Models and the Jones Polynomial”, *Topology* 26 (1987), 395–407.
- Louis H. Kauffman, *On Knots*, Annals of Mathematics Studies 115, Princeton University Press (1987).
- W. B. R. Lickorish, *An Introduction to Knot Theory*, Graduate Texts in Mathematics 175, Springer (1997), capítulos sobre o polinômio de Jones e relações de skein.

A relação de skein é uma caracterização clássica do polinômio de Jones. Esta etapa não reivindica novidade matemática.

## 6. Conclusão e limites

A relação de skein transforma o cálculo global por soma de estados numa identidade local entre três diagramas. A convenção adotada é:
\[
q^{-1}V_+-qV_-=(q^{1/2}-q^{-1/2})V_0.
\]
A dedução elimina a segunda resolução e usa apenas a normalização pelo writhe. O verificador automatiza exemplos apresentados como fechos de tranças, mas não implementa ainda um parser geral de diagramas planares nem reconhece automaticamente triplas arbitrárias.

## Próxima etapa — 463

Construir um procedimento recursivo de cálculo do Jones por skein:
1. escolher um cruzamento e produzir \(L_+,L_-,L_0\);
2. resolver a recorrência com um conjunto explícito de diagramas base;
3. controlar a terminação por uma medida bem definida (número de cruzamentos e ordem de troca);
4. comparar os resultados com a soma de estados;
5. testar o algoritmo em tranças pequenas e discutir o crescimento da árvore de skein.

## Arquivos

- Verificador: \`scripts/borromean_stage462_jones_skein.py\`
- Certificado: \`certificados/borromean_stage462_jones_skein.json\`
- Workflow: \`.github/workflows/borromean-stage462.yml\`

**Status:** homologada; 12 verificações simbólicas exatas aprovadas e CI concluído com sucesso (run 49541366614).
