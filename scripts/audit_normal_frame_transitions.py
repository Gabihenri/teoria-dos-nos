"""Exact GL+(3,Q) transition matrices between adjacent segment frames."""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import TypeAlias
from scripts.audit_r1_normal_frames import audit_r1_normal_frames, Vector3, _cross, _dot

Q=Fraction
Matrix3=tuple[tuple[Q,Q,Q],tuple[Q,Q,Q],tuple[Q,Q,Q]]

@dataclass(frozen=True)
class NormalFrameTransitionAudit:
    errors: tuple[str,...]
    matrices: tuple[Matrix3,...]
    determinants: tuple[Q,...]
    @property
    def certified(self)->bool:
        return not self.errors and bool(self.matrices)

def _columns_to_rows(cols:tuple[Vector3,Vector3,Vector3])->Matrix3:
    return tuple(tuple(cols[j][i] for j in range(3)) for i in range(3))

def _transition(old:tuple[Vector3,Vector3,Vector3],new:tuple[Vector3,Vector3,Vector3])->tuple[Matrix3,Q]:
    a,b,c=new
    det=_dot(a,_cross(b,c))
    rows=(_cross(b,c),_cross(c,a),_cross(a,b))
    # new-frame coordinates = inverse(new basis) * old basis
    old_rows=_columns_to_rows(old)
    matrix=tuple(
        tuple(sum(rows[i][k]*old_rows[k][j] for k in range(3))/det for j in range(3))
        for i in range(3)
    )
    return matrix,det

def audit_normal_frame_transitions(vertices:tuple[Vector3,...])->NormalFrameTransitionAudit:
    frame=audit_r1_normal_frames(vertices)
    if not frame.certified:
        return NormalFrameTransitionAudit(tuple(frame.errors),(),())
    bases=tuple((d,n,m) for d,n,m in zip(frame.tangents,frame.first_normals,frame.second_normals))
    matrices=[]; dets=[]; errors=[]
    for i in range(len(bases)-1):
        matrix,det_new=_transition(bases[i],bases[i+1])
        det_old=_dot(bases[i][0],_cross(bases[i][1],bases[i][2]))
        transition_det=det_old/det_new
        if transition_det<=0:
            errors.append(f"transition {i+1} is not orientation preserving")
        matrices.append(matrix); dets.append(transition_det)
    return NormalFrameTransitionAudit(tuple(errors),tuple(matrices),tuple(dets))
