# Reidemeister Moves: Local Models, Conventions, and Consequences

> **Editorial status — working English translation.** This draft is translated from the Portuguese research chapter. It has not yet undergone independent mathematical review, copy-editing, or publisher-specific formatting. The local preservation arguments are presented as the chapter's scope; the global converse is referred to the preceding chapter. Bibliographic details remain to be verified.

## 1. Aim and Scope

This chapter isolates the diagrammatic part of the Reidemeister theorem. Its purpose is to describe precisely what changes under each of the three local operations, why over/under information is indispensable, and which conclusions can be drawn without confusing diagram equivalence with ambient isotopy.

We work with regular diagrams of tame links in \(\mathbb R^3\), obtained by generic projection to \(\mathbb R^2\). A regular diagram has finitely many transverse double points and no triple points or tangencies. At each crossing, the branch that passes over the other is specified.

The discussion is not intended to replace the global proof of the theorem. The sufficiency direction—that every ambient isotopy gives rise to a finite sequence of these moves—depends on the general-position argument and the hypotheses stated in the preceding chapter.

## 2. Local Data of a Diagram

A diagram may be regarded as a graph immersed in the plane, together with pairing data for the four half-branches at each vertex and a choice of overpassing branch. The vertices are the crossings; points that are not vertices lie on regular arcs.

To study a move, choose a closed disk \(D\subset\mathbb R^2\) such that:

- the boundary \(\partial D\) contains no crossings;
- the diagram meets \(\partial D\) transversely in finitely many points;
- the modification takes place in the interior of \(D\);
- the diagram is fixed outside \(D\).

The local description is valid only when the over/under data can be realized by disjoint spatial arcs. Equality of planar drawings without this information is not equivalence of knot or link diagrams.

## 3. Move I: Creating or Removing a Curl

Move I replaces, inside a disk, a simple arc by an arc containing a small curl with one crossing, or performs the reverse operation. There are two mirror-image variants, depending on the orientation of the curl and the choice of overpassing branch.

**Lemma 3.1 (Local preservation under Move I).** A type-I move preserves the link type when interpreted with its over/under information and realized inside a spatial ball whose boundary fixes the entry and exit points of the arc.

**Proof.** Let \(B\subset\mathbb R^3\) be a ball containing the modified portion of the arc and disjoint from the rest of the link. The initial and final arcs have the same endpoints on \(\partial B\). The small curl can be introduced or removed by an isotopy of the arc in the interior of \(B\), with its endpoints fixed. The height choice at the crossing is precisely the one corresponding to this spatial realization without self-intersection. Extending the isotopy by the identity outside \(B\) gives an ambient isotopy of the link. \(\square\)

**Remark.** Move I changes the number of crossings by one. Thus, the crossing number of a diagram is not, in general, an invariant of link type. The minimum number of crossings among all diagrams of a given link type is a different definition and requires a global minimization.

## 4. Move II: Birth or Cancellation of Two Crossings

Move II replaces two disjoint arcs in the disk by two arcs that intersect transversely at two points, or removes that configuration. The two crossings must have over/under data compatible with two spatial branches that remain disjoint.

There are two usual geometric variants, related by reflection or by interchanging the upper and lower roles. The essential condition is not the appearance of the planar trace alone, but whether the two branches can be lifted to disjoint arcs in \(B\). In the convention shown in Figure 4.1, both components are oriented from left to right, and the horizontal branch is the overpass at both crossings. The lower branch crosses the horizontal projection in opposite transverse directions at the two points, so the crossing signs are opposite.\n\n**Figure 4.1 (type-II move).** [Vector diagram](../../diagramas/reidemeister-II.svg): two arcs with no crossings and the configuration with two transverse crossings and explicit over/under data. The drawing is a working schematic. Its left-panel heading and right-panel endpoint arrowheads were repositioned in the latest visual correction; independent mathematical review is still required.

**Lemma 4.1 (Local preservation under Move II).** An admissible type-II move preserves link type.

**Proof.** Inside a ball \(B\), the two spatial arcs are disjoint both before and after the modification. The projection displays two crossings because the projection direction no longer separates the corresponding points of the arcs. The deformation can be carried out by an isotopy of the two arcs, relative to their points of intersection with \(\partial B\), keeping them disjoint at every time. Outside \(B\), the link remains fixed. Extending by the identity gives an ambient isotopy. \(\square\)

**Combinatorial consequence.** Move II changes the number of crossings by two. Hence the parity of the number of crossings of a diagram is preserved by Move II, but not by Move I. No link invariant follows from this observation, since Move I is also part of Reidemeister equivalence.

## 5. Move III: Passing a Branch Across a Crossing

Move III involves three branches, each pair of which participates in a crossing. One branch is moved across the crossing formed by the other two. Both the initial and final configurations have three crossings; the local arrangement changes, but the number of crossings does not.

Admissibility requires a coherent height ordering of the three branches. In particular, the branch passing through the crossing region must remain above or below the other two in a way compatible with a spatial realization. A drawing with contradictory height data does not represent a type-III move of link diagrams.

**Figure 5.1 (type-III move).** [Vector diagram](../../diagramas/reidemeister-III.svg): three strands A, B, and C with the total height order A above B above C in both states. Gaps mark the underpasses. The triple point occurs only in the intermediate critical projection. The latest visual correction separates the endpoint arrowheads in both panels while retaining the crossing configuration and height order. This is a working figure and still requires independent mathematical review.\n\n**Lemma 5.1 (Local preservation under Move III).** An admissible type-III move preserves link type.

**Proof.** Choose a ball \(B\) containing the three involved segments and no other part of the link. The initial spatial configuration can be continuously deformed to the final configuration by moving the designated branch, without allowing intersections among the spatial branches. The triple crossing occurs only in the critical projection; it is not a triple point of the link in \(\mathbb R^3\). The deformation is relative to the boundary of the ball and, extended by the identity outside the ball, defines an ambient isotopy. \(\square\)

**Remark.** Move III does not change the number of crossings. This does not make it dispensable: equivalence of diagrams representing the same link generally requires all three types of moves.

## 6. Planar Isotopy and Local Support

In addition to the three moves, one allows the diagram to be deformed in the plane without creating tangencies, triple points, or changes in crossing data. This operation is called planar isotopy of the diagram.

Planar isotopy is not a fourth Reidemeister move. It changes only the geometric placement of the drawing while preserving its combinatorial structure and over/under data.

The statement that “a move takes place in a disk” is a localization convention. To turn the projected description into an ambient isotopy, one must choose a spatial ball over that disk and verify that:

1. the portion of the link inside the ball is exactly the portion involved;
2. the points where the arcs meet the boundary are fixed;
3. the spatial arcs remain embedded and pairwise disjoint;
4. the local isotopy extends by the identity outside the ball.

These conditions explain why crossing data cannot be omitted.

## 7. What the Moves Allow Us to Conclude

**Proposition 7.1.** If two regular diagrams are related by a finite sequence of planar isotopies and admissible type-I, type-II, and type-III moves, then they represent ambient-isotopic links.

**Proof.** Each planar isotopy preserves the link type represented by the diagram. By Lemmas 3.1, 4.1, and 5.1, each admissible local move also preserves link type. A finite composition of ambient isotopies is an ambient isotopy. \(\square\)

The converse is the global part of the Reidemeister theorem. It does not follow from the three local lemmas: one must show that an ambient isotopy can be put in general position with respect to the projection, so that the resulting movie of diagrams passes through only finitely many local events of types I, II, and III.

## Figure plan (not yet approved)\n\nA dedicated working vector figure for type I is now available at diagramas/reidemeister-I.svg. It shows the simple arc, the one-crossing curl, the over/under convention, and a reversible local arrow. It is not yet approved: the spatial realization, both curl-sign variants, caption, and alternative text require independent mathematical review. Types II and III still require dedicated figures with complete height data. The combined SVG remains an unapproved overview.\n\n## 8. Comparison Table

| Move | Local configuration | Change in crossing count | Event in a generic movie |
|---|---|---:|---|
| I | Birth/removal of a curl | \(+1\) or \(-1\) | Singular event of one projected branch |
| II | Birth/cancellation of a pair | \(+2\) or \(-2\) | Tangency between two branches |
| III | One branch passes across the crossing of two others | \(0\) | Transverse triple point |

The table summarizes the event types; it does not replace the classification of singularities or the verification of height data.

## 9. Misinterpretations to Avoid

1. **Ignoring over/under information.** A planar drawing without height data does not determine a link.
2. **Treating the triple crossing as a spatial intersection.** In Move III, the triple point belongs to the critical projection; the three spatial branches remain disjoint.
3. **Claiming that crossing count is invariant.** Move I changes it.
4. **Confusing necessity and sufficiency.** Local preservation is direct; the converse depends on the global general-position argument.
5. **Promising an efficient algorithm.** The theorem guarantees the existence of a finite sequence, but by itself provides no efficient bound for finding one.

## 10. Epistemic Status and Dependencies

- **Classical results used:** moves I, II, and III preserve link type; equivalence under these moves characterizes ambient isotopy for regular diagrams of tame links, under the hypotheses of the Reidemeister theorem.
- **Argument presented here:** the preservation direction, using local arguments in spatial balls.
- **Global dependency:** general position, transversality, and classification of the exceptional events in the movie of diagrams, as discussed in the preceding chapter.
- **Not claimed:** a new proof of the classical theorem, an independent classification of all singularities, or an efficient decision algorithm.

## References

- K. Reidemeister, *Knotentheorie*, Ergebnisse der Mathematik und ihrer Grenzgebiete, Springer, 1932. The edition, publication details, and pagination must be checked against the copy actually consulted.
- C. C. Adams, *The Knot Book: An Elementary Introduction to the Mathematical Theory of Knots*. The edition and relevant chapter must be specified.
- A. Kawauchi, *A Survey of Knot Theory*, Birkhäuser, 1996, Appendix A.

These references are preliminary pointers. The exact editions and page references must be verified before the final bibliographic version.
