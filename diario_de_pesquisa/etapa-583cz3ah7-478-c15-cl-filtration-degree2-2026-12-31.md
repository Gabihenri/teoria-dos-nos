# Etapa 583-CZ.3-AH.7.478-C15 — filtração de Cartan–Leray em grau dois

**Data:** 31/12/2026  
**Verificador:** \`verificadores/ah7478_c15_cl_filtration_degree2.py\`

## 1. Filtração

A sequência espectral de Cartan–Leray da cobertura \(T^4\to M_i\), após as diferenciais já auditadas nas AH.457–470, tem em grau total dois apenas os termos
\[
E_\infty^{0,2}\cong\mathbb Z^2,\qquad
E_\infty^{1,1}=T_i.
\]
A filtração fornece a sequência exata
\[
0\longrightarrow T_i
\longrightarrow H^2(M_i;\mathbb Z)
\xrightarrow{\mathrm{res}}
\mathbb Z^2
\longrightarrow0.
\]
O mapa à direita é a restrição ao recobrimento toroidal, com imagem identificada na AH.471.

## 2. A extensão abrange a ambiguidade

Como o quociente \(\mathbb Z^2\) é livre, a sequência exata se cinde abstratamente:
\[
H^2(M_i;\mathbb Z)\cong \mathbb Z^2\oplus T_i.
\]
Mas essa cisão não é canônica. Se \(z_i=x_1\smile x_2\) é um levantamento da classe livre \(w_i\), então qualquer outro levantamento de \(w_i\) é \(z_i+t\), com \(t\in T_i\). A projeção \(w_i\), mesmo sendo primitiva, não escolhe entre esses levantamentos.

A AH.471 determina \(w_1=(1,6)\), \(w_2=(-1,6)\), \(w_3=(1,-6)\). Assim, a componente torsional relativa a uma cisão previamente escolhida tem respectivamente duas, uma e uma coordenadas binárias.

## 3. Conclusão metodológica

A informação associada graduada da sequência espectral não determina a parcela torsional do produto. Para obtê-la é preciso fixar uma cisão concreta, por exemplo por cociclos celulares explícitos, e reduzir o representante global de AH.476 nessa base. A etapa evita confundir uma decomposição abstrata com uma identificação canônica das coordenadas.

**Demonstrado:** sequência exata da filtração em grau dois, cisão abstrata e dimensão exata da ambiguidade do levantamento.

**Em aberto:** a coordenada torsional do produto cup numa base celular integral especificada.
