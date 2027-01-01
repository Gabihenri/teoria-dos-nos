# The Unknot and the Hopf Link: Fundamental Examples and Invariants

> **Editorial status — working English translation.** This draft translates the Portuguese research chapter. It has not undergone independent mathematical refereeing, academic English copy-editing, or publisher-specific formatting. The conventions and computational claims below are preserved from the source and remain subject to the checks listed in the companion translation audit. The Hopf-link SVG is schematic and is not yet approved as evidence of orientation or crossing signs.

## 1. Aim and Conventions

This chapter brings together two basic examples studied in the research notebook: the unknot and the positive Hopf link. In controlled settings, they illustrate the relationship among diagrams, Reidemeister moves, fundamental groups, and polynomial invariants.

A **knot** is a simple closed curve embedded in \(S^3\); a **link** is a finite union of pairwise disjoint such curves. Diagrams are regular projections equipped with overcrossing information. We write \(c(D)\) for the number of crossings in a diagram \(D\), and \(c(L)\) for the minimum number of crossings among all diagrams representing the link type \(L\).

The Jones expressions below use the convention fixed in research-diary stages 459–463:
\[
\delta=-A^2-A^{-2},\qquad
V_L(q)=(-A^3)^{-w(D)}\langle D\rangle,\qquad q=A^{-4}.
\]
For the Alexander polynomial, we distinguish the knot polynomial, defined up to units \(\pm t^k\) and presented symmetrically when possible, from the multivariable link polynomial, also considered up to Laurent units. A multivariable specialization is not identified with a univariate normalization unless the convention is stated.

## 2. The Unknot

The **unknot** \(U\) is the ambient-isotopy class of a circle that bounds an embedded disk in \(S^3\). Its minimal diagram is a simple closed curve in the plane with no crossings:
\[
c(U)=0.
\]

A curl drawn on an arc does not create a new knot type: when its over/under data are compatible, it can be removed by a type-I Reidemeister move. The file \`diagramas/unknot-reidemeister-I.svg\` illustrates this simplification. The drawing is schematic and does not specify a crossing sign.

### 2.1. Polynomial Invariants

A Seifert surface for \(U\) may be chosen to be a disk. Since \(H_1(D^2;\mathbb Z)=0\), the Seifert matrix is empty. With the convention \(\det(\varnothing)=1\), we obtain
\[
\Delta_U(t)=1.
\]

For the crossing-free diagram, the writhe is \(w(D)=0\), and the base case of the Kauffman bracket for a single circle gives
\[
V_U(q)=1.
\]

These values agree with the base-case checks recorded in Stage 512. The script described there is not a general diagram parser: it checks the empty matrix, the number of components and crossings, and the normalization of the values.

## 3. The Positive Hopf Link

The Hopf link \(H=K_1\cup K_2\) is the two-component link represented by the closure of the positive two-strand braid
\[
\widehat{\sigma_1^2}.
\]
Since the permutation associated with \(\sigma_1^2\) is the identity, its closure has two components. A schematic diagram is provided in \`diagramas/hopf-link.svg\`.

### 3.1. Linking Number

Orient the two components compatibly with the positive braid. The linking number is defined by
\[
\operatorname{lk}(K_1,K_2)
=\frac12\sum_{c\text{ mixed}}\operatorname{sgn}(c),
\]
where the sum ranges over crossings between distinct components. In the diagram of \(\widehat{\sigma_1^2}\), there are two positive mixed crossings. Hence
\[
\operatorname{lk}(K_1,K_2)=\frac12(1+1)=1.
\]

Reversing the orientation of exactly one component changes the sign; the absolute value remains \(1\). For the two-component unlink, the linking number is zero. Thus the Hopf link is not isotopic to the unlink.

**Figure qualification.** The current Hopf SVG does not yet provide a fully audited orientation and over/under convention. The positive sign in this subsection is determined by the stated braid and orientation convention, not by treating the current schematic as a verified signed diagram. The SVG must be revised and independently checked before it is used as a production figure.

### 3.2. Minimality of the Crossing Number

The displayed braid diagram has two crossings. To show that this number is minimal, observe that in any oriented diagram of a two-component link, the sum of the signs of the mixed crossings is \(2\operatorname{lk}(K_1,K_2)\). If the total number of crossings were at most one, there could be at most one mixed crossing, and the absolute value of that sum would be at most one. This contradicts
\[
\left|2\operatorname{lk}(K_1,K_2)\right|=2.
\]
Therefore \(c(H)\geq 2\). Since the braid diagram has \(c(D)=2\), we conclude that
\[
c(H)=2.
\]
This conclusion depends on the invariance of linking number and the stated diagrammatic formula, not on visual inspection alone.

### 3.3. Exterior and Fundamental Group

The exterior of the Hopf link is homeomorphic to \(T^2\times I\). Since \(T^2\times I\) deformation-retracts onto \(T^2\),
\[
\pi_1(S^3\setminus H)\cong \pi_1(T^2)
\cong \langle a,b\mid aba^{-1}b^{-1}=1\rangle
\cong \mathbb Z^2.
\]

Here \(S^3\setminus H\) denotes the link complement; it has the same fundamental group as the exterior obtained by removing open tubular neighborhoods of the components. For the two-component unlink, the fundamental group of the complement is the free group \(F_2\). Although both groups have abelianization \(\mathbb Z^2\), they are not isomorphic: \(\mathbb Z^2\) is abelian, whereas \(F_2\) is not. This contrast shows why abelianization alone loses information.

### 3.4. Multivariable Alexander Polynomial

Under the multivariable convention adopted in Stage 513, the universal abelian cover of the exterior \(T^2\times I\) is \(\mathbb R^2\times I\), which is contractible. The corresponding Alexander module is zero, and its order polynomial is the unit:
\[
\Delta_H(x,y)=1
\]
up to units in the Laurent polynomial ring.

The cellular description used by the verifier has
\[
d_1=\begin{pmatrix}x-1&y-1\end{pmatrix},
\qquad
d_2=\begin{pmatrix}1-y\\x-1\end{pmatrix},
\]
and \(d_1d_2=0\). The stage record explains the identification of \(\ker d_1\) with \(\operatorname{im}d_2\). The result must be read under the stated multivariable convention and must not be confused with a univariate specialization.

### 3.5. Jones Polynomial

For the positive closure of \(\sigma_1^2\), the writhe is \(w=2\), and the bracket computed by the state sum is
\[
\langle H\rangle=-A^4-A^{-4}.
\]
Applying the normalization fixed in Section 1 gives
\[
\boxed{V_H(q)=-q^{1/2}-q^{5/2}.}
\]
The two-component unlink has
\[
V_{U_2}(q)=-(q^{1/2}+q^{-1/2}).
\]
Therefore, under this convention, the Jones polynomial distinguishes the positive Hopf link from the unlink. The documented calculation reuses the state-sum engine for braid closures; it is not an independent implementation for arbitrary planar diagrams.

## 4. Comparison Table

| Object | Components | Minimal crossing number | Alexander | Jones |
|---|---:|---:|---|---|
| Unknot \(U\) | 1 | 0 | \(\Delta_U(t)=1\) | \(V_U(q)=1\) |
| Positive Hopf link \(H\) | 2 | 2 | \(\Delta_H(x,y)=1\), multivariable and up to units | \(-q^{1/2}-q^{5/2}\) |
| Two-component unlink \(U_2\) | 2 | 0 | Depends on the adopted multivariable normalization | \(-(q^{1/2}+q^{-1/2})\) |

The table does not permit comparisons of Alexander expressions under different conventions without an explicit conversion. In particular, the unit multivariable polynomial assigned to the Hopf link under this convention does not mean that all of its link data are trivial: the linking number and fundamental group distinguish the Hopf link from the unlink.

## 5. What These Examples Teach Us About Invariants

1. **An invariant can distinguish without classifying.** The linking number separates the Hopf link from the unlink; it is not a complete classifier of links.
2. **The fundamental group can retain information lost by abelianization.** Here \(F_2\) and \(\mathbb Z^2\) have the same abelianization but are distinct groups.
3. **Normalization matters.** The Jones expression depends on the variable and crossing convention. Under the convention fixed here, mirroring corresponds to \(q\mapsto q^{-1}\).
4. **Computational tests have limited scope.** The verifiers from Stages 512–515 and 555 check the encoded identities and examples; by themselves, they do not prove general invariance or process arbitrary diagrams.
5. **Equal polynomials do not imply isotopy.** Alexander and Jones polynomials are powerful invariants, but they are not complete.

## 6. Epistemic Status and Traceability

- **Classical results used:** the definition and basic properties of the unknot; the diagrammatic formula for linking number; the description of the Hopf-link exterior; and invariance of the Alexander and Jones polynomials under the appropriate conventions.
- **Specific documented calculations:** Stage 512 (unknot), Stages 513–515 (Hopf link, group, and presentations), and Stages 554–555 (cross-audit and normalization checks).
- **Computational verification:** the records cite successful CI runs for the specific scopes described in each stage. This validates the implemented tests, not the general proofs.
- **Limitations retained:** the SVG diagrams are schematic; the Jones calculation is implemented for encoded braid closures; the advanced bibliography and some orientation conventions still require editorial checking.
- **Not claimed:** a new classification theorem, completeness of the invariants, originality, or priority.

## References and Internal Records

- J. W. Alexander, “Topological Invariants of Knots and Links,” *Transactions of the American Mathematical Society* 30 (1928), 275–306.
- R. H. Fox, “Free Differential Calculus. I. Derivation in the Free Group Ring,” *Annals of Mathematics* 57 (1953), 547–560.
- L. H. Kauffman, “State Models and the Jones Polynomial,” *Topology* 26 (1987), 395–407.
- D. Rolfsen, *Knots and Links*. Full publication details and the edition consulted remain to be supplied.
- C. C. Adams, *The Knot Book*. Full publication details and the edition consulted remain to be supplied.

Internal records: \`diario_de_pesquisa/etapa-512-no-trivial-2026-12-15.md\`, \`etapa-513-enlace-hopf-2026-12-15.md\`, \`etapa-514-grupo-fundamental-hopf-2026-12-15.md\`, \`etapa-515-apresentacoes-wirtinger-2026-12-15.md\`, \`etapa-554-auditoria-cruzada-fundamentos-invariantes-2026-12-15.md\`, and \`etapa-555-auditoria-normalizacoes-alexander-jones-2026-12-15.md\`.

**Release status:** working translation only. Do not submit or circulate as a final sample until the crossing conventions, Hopf figure, Alexander module convention, bibliography, mathematical arguments, and English prose have been independently reviewed.
