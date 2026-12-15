# Etapa 346 — Certificados explícitos da ação nos relatores de Schreier — 15/12/2026

## Objetivo

Eliminar a ressalva que acompanhava a Etapa 342: demonstrar, por identidades explícitas no grupo livre ambiente, que a ação \(\sigma\) envia cada um dos oito relatores da apresentação de Reidemeister–Schreier de \(K\) ao fecho normal desses relatores.

## Transporte da identidade ambiente

A Etapa 340 fornece:
\[
\sigma(A)=y_1B^{-1}y_1^{-1}\,y_2A^{-1}y_2^{-1},
\qquad
\sigma(B)=zAz^{-1}.
\]
Um relator de Schreier tem a forma \(R_{q,j}=t_qR_jt_q^{-1}\), com \(t_q\) na transversal \(T=\{1,b,c,bc\}\) e \(R_j\in\{A,B\}\).

Aplicando \(\sigma\), cada fator ambiente tem a forma
\[
xR_j^{\varepsilon}x^{-1},
\qquad x=\sigma(t_q)y.
\]
Se \(t_r\) é o representante da classe de \(x\) em \(G/K\), então
\[
k=xt_r^{-1}\in K,\qquad
xR_j^\varepsilon x^{-1}
=k(t_rR_j^\varepsilon t_r^{-1})k^{-1}.
\]
O termo central é precisamente um dos oito relatores de Schreier (ou seu inverso), e \(k\) é reescrito nos nove geradores de Schreier. Isso produz uma decomposição explícita em conjugados dos relatores de \(K\).

## Verificação implementada

O script:
1. reconstrói a transversal e a reescrita de Schreier da Etapa 342;
2. verifica a origem dos oito relatores;
3. reutiliza as identidades de fecho normal da Etapa 340;
4. decompõe cada conjugador ambiente como \(k t_r\);
5. reescreve \(k\) nos geradores de Schreier;
6. expande ambos os lados no grupo livre ambiente e exige igualdade por redução livre.

A saída registra, para cada um dos oito relatores, os índices dos relatores de Schreier usados, os conjugadores em \(K\), os sinais e a identidade expandida verificada.

## Arquivos

- Script: \texttt{scripts/borromean_stage346_schreier_action_relator_certificates.py}
- Certificado: \texttt{certificados/borromean_stage346_schreier_action_relator_certificates.json}
- Workflow: execução sequencial após a Etapa 345.

## Consequência e cautela

Se as oito identidades forem verificadas pela execução independente da CI, \(\sigma\) induz um endomorfismo da apresentação de \(K\). Como \(\sigma^3=1\) já é verificado no grupo livre ambiente, a aplicação induzida tem inversa \(\sigma^2\), portanto é um automorfismo de ordem dividindo três. A não trivialidade pode ser verificada pela ação induzida em um quociente apropriado.

Esta etapa não classifica \(H^1(C_3,K)\), não conta classes de conjugação torcida e não determina o número de componentes singulares do enlace.

**Classificação:** construção algorítmica de oito certificados explícitos de preservação da apresentação; o resultado só será considerado verificado após a CI executar o script e publicar o JSON.
