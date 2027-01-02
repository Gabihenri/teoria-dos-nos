#!/usr/bin/env python3
"""AH.7.894: exact bounded search for rational nonlinear PL perturbations.

Candidate family:
 P_i(t)=P_i(0)+t(P_i(1)-P_i(0))+t(1-t) Q_i,
 with rational constant Q_i and Q_i=0 at the six marked endpoints.
The verifier uses exact rational polynomials and Sturm root counts on (0,1).
Orientation roots are isolated exactly and classified by segment-parameter
incidence. Supporting-line alignments with all endpoint parameters outside
the closed segments are recorded as benign, not counted as failures.
"""
from fractions import Fraction as Q
from functools import cmp_to_key, lru_cache
from time import perf_counter
from pathlib import Path
import importlib.util
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"verificadores"/"tn_v_008_semialgebraic_candidate.py"
spec=importlib.util.spec_from_file_location("candidate",SOURCE)
base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
transport=base.transport
T=sp.Symbol("t")
PAIRS=(("A","B"),("A","C"),("B","C"))


def load_states():
    import xml.etree.ElementTree as ET
    root=ET.parse(ROOT/"diagramas"/"reidemeister-III.svg").getroot()
    model=tuple((Q(x),Q(y)) for x,y in transport.MODEL)
    states={}
    for panel in ("before","after"):
        poly=tuple((Q(x),Q(y)) for x,y in transport.POLYGONS[panel])
        center=tuple(Q(x) for x in transport.CENTERS[panel])
        states[panel]={name:transport.transport_path(
            transport.parse_path(root,f"riii-{panel}-{name}"),poly,center,model)
            for name in transport.LABELS}
    for name in transport.LABELS:
        p0,p1=states["before"][name],states["after"][name]
        knots=base.common_subdivision(p0,p1)
        states["before"][name]=tuple(base.evaluate(p0,u) for u in knots)
        states["after"][name]=tuple(base.evaluate(p1,u) for u in knots)
        assert states["before"][name][0]==states["after"][name][0]
        assert states["before"][name][-1]==states["after"][name][-1]
    return states


def poly_point(p0,p1,q):
    # q is either a rational vector (legacy degree 0) or two coefficient
    # tuples (x(t), y(t)); multiplication by t(1-t) fixes both endpoints.
    if len(q)==2 and isinstance(q[0], tuple):
        qx=sum(sp.Rational(c.numerator,c.denominator)*T**k for k,c in enumerate(q[0]))
        qy=sum(sp.Rational(c.numerator,c.denominator)*T**k for k,c in enumerate(q[1]))
    else:
        qx=sp.Rational(q[0].numerator,q[0].denominator)
        qy=sp.Rational(q[1].numerator,q[1].denominator)
    out=[]
    for k,qk in enumerate((qx,qy)):
        a=sp.Rational(p0[k].numerator,p0[k].denominator)
        b=sp.Rational(p1[k].numerator,p1[k].denominator)
        out.append(sp.expand(a+T*(b-a)+T*(1-T)*qk))
    return tuple(out)


def polynomial_candidate_vectors(counts,degree,scale,mode):
    """Rational Q_i(t) coefficients, independent by strand and vertex."""
    out=[]
    for strand,n in enumerate(counts):
        row=[]
        for i in range(n):
            if i in (0,n-1):
                row.append(((Q(0),)*(degree+1),(Q(0),)*(degree+1)))
                continue
            xs=[]; ys=[]
            for k in range(degree+1):
                if mode=="independent":
                    nx=((i+2)*(strand+3)*(k+5)*7+i*i+3*k)%19-9
                    ny=((i+3)*(strand+5)*(k+7)*11+2*i*i+k)%23-11
                    dx=41+2*strand+3*k; dy=47+2*strand+2*k
                elif mode=="sparse":
                    active_x=((i+strand+k)%max(2,n-2)==0)
                    active_y=((2*i+strand+2*k)%max(2,n-2)==1)
                    nx=(strand+1)*(k+1) if active_x else 0
                    ny=-(strand+2)*(k+1) if active_y else 0
                    dx=29+strand+2*k; dy=31+strand+3*k
                else:
                    raise ValueError(mode)
                xs.append(Q(scale*nx,dx)); ys.append(Q(scale*ny,dy))
            row.append((tuple(xs),tuple(ys)))
        out.append(tuple(row))
    return tuple(out)


def directed_shift_D_along_AB(states,scale):
    """Move D tangentially to AB; this preserves the determinant F_D."""
    counts=tuple(len(states["before"][name]) for name in ("A","B","C"))
    controls=[[(Q(0),Q(0)) for _ in range(n)] for n in counts]
    # Recurring event: AB is strand A segment 1; D is endpoint 1
    # of strand B segment 0. Q_D(t)=scale*(B_A(t)-A_A(t)).
    a0=states["before"]["A"][1]; a1=states["after"]["A"][1]
    b0=states["before"]["A"][2]; b1=states["after"]["A"][2]
    vx0=b0[0]-a0[0]; vy0=b0[1]-a0[1]
    vx1=(b1[0]-a1[0])-vx0; vy1=(b1[1]-a1[1])-vy0
    controls[1][1]=((scale*vx0,scale*vx1),(scale*vy0,scale*vy1))
    return tuple(tuple(row) for row in controls)



def directed_normal_B4_to_C6(states,scale):
    """Move B vertex 4 normally to C segment 6 to target the first B/C [4,6] event."""
    counts=tuple(len(states["before"][name]) for name in ("A","B","C"))
    controls=[[(Q(0),Q(0)) for _ in range(n)] for n in counts]
    c0=states["before"]["C"][6]; c1=states["after"]["C"][6]
    d0=states["before"]["C"][7]; d1=states["after"]["C"][7]
    ux0=d0[0]-c0[0]; uy0=d0[1]-c0[1]
    ux1=(d1[0]-c1[0])-ux0; uy1=(d1[1]-c1[1])-uy0
    controls[1][4]=((-scale*uy0,-scale*uy1),(scale*ux0,scale*ux1))
    return tuple(tuple(row) for row in controls)



def directed_combined_B4_C6(states, normal_scale, tangent_scale):
    """Combined rational normal+tangential control of B[4] relative to C[6].

    For u(t)=C7(t)-C6(t), the determinant
    F(t)=orient(C6,C7,B4) changes by
      t(1-t) * normal_scale * ||u(t)||^2.
    The tangential term is parallel to u and contributes exactly zero.
    Thus strict positivity of F(t)+t(1-t)*normal_scale*||u(t)||^2
    on (0,1), together with nonzero ||u||^2, is a sufficient exact
    evasion condition for this targeted support-line contact. The complete
    movie is still certified by audit_candidate.
    """
    counts=tuple(len(states["before"][name]) for name in ("A","B","C"))
    controls=[[(Q(0),Q(0)) for _ in range(n)] for n in counts]
    c0=states["before"]["C"][6]; c1=states["after"]["C"][6]
    d0=states["before"]["C"][7]; d1=states["after"]["C"][7]
    ux0=d0[0]-c0[0]; uy0=d0[1]-c0[1]
    ux1=(d1[0]-c1[0])-ux0; uy1=(d1[1]-c1[1])-uy0
    controls[1][4]=((tangent_scale*ux0-normal_scale*uy0,
                     tangent_scale*ux1-normal_scale*uy1),
                    (tangent_scale*uy0+normal_scale*ux0,
                     tangent_scale*uy1+normal_scale*ux1))
    return tuple(tuple(row) for row in controls)

def directed_normal_D_to_AB(states,scale):
    """Move marked vertex D normally to AB, targeted at the recurring B/C contact.

    For the active AB support line, F_D(t)=orient(A_1(t),A_2(t),D(t)).
    Adding Q_D=scale*J(B_A(t)-A_A(t)) changes F_D by
    scale*t*(1-t)*||B_A(t)-A_A(t)||^2, strictly positive on (0,1)
    whenever the AB edge is nondegenerate. This is the exact targeted
    evasion condition; the full movie still requires the global audit.
    """
    counts=tuple(len(states["before"][name]) for name in ("A","B","C"))
    controls=[[(Q(0),Q(0)) for _ in range(n)] for n in counts]
    a0=states["before"]["A"][1]; a1=states["after"]["A"][1]
    b0=states["before"]["A"][2]; b1=states["after"]["A"][2]
    vx0=b0[0]-a0[0]; vy0=b0[1]-a0[1]
    vx1=(b1[0]-a1[0])-vx0; vy1=(b1[1]-a1[1])-vy0
    controls[1][1]=((-scale*vy0,-scale*vy1),(scale*vx0,scale*vx1))
    return tuple(tuple(row) for row in controls)


@lru_cache(maxsize=500000)
def orient(a,b,c):
    return sp.expand((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))


def strict_cross(vals):
    return vals[0]*vals[1]<0 and vals[2]*vals[3]<0


def exact_no_roots(expr):
    p=poly_qq(expr)
    if p.is_zero: return False
    return p.count_roots(0,1)==0


def sign_at(expr,t):
    v=sp.sign(expr.subs(T,t))
    return int(v)


def candidate_vectors(counts,scale,mode):
    # Deterministic rational controls; each strand has its own subdivision size.
    out=[]
    for strand,n in enumerate(counts):
        row=[]
        for i in range(n):
            if i in (0,n-1):
                row.append((Q(0),Q(0)));continue
            if mode=="zero":
                x=y=Q(0)
            elif mode=="alternating":
                x=Q(scale*((-1)**(i+strand))*(strand+1),10)
                y=Q(scale*((-1)**(i+1))*(3-strand),14)
            elif mode=="linear":
                x=Q(scale*(i-1)*(strand+1),20)
                y=Q(scale*(n-i-2)*(strand+1),24)
            elif mode=="quadratic":
                x=Q(scale*(i-1)*(n-i-2)*(strand+1),100)
                y=Q(scale*((-1)**strand)*(i-1)*(n-i-2),120)
            elif mode=="independent":
                # Distinct modular coefficients per strand and vertex; no shared
                # alternating/linear profile. Endpoints remain fixed above.
                x=Q(scale*(((i+2)*(strand+3)*7 + i*i) % 13 - 6),31+2*strand)
                y=Q(scale*(((i+3)*(strand+5)*11 + 2*i*i) % 17 - 8),37+2*strand)
            elif mode=="sparse":
                # Sparse impulses at different interior vertices on each strand.
                x=Q(scale*((1 if i==(strand+1)%(n-2)+1 else 0) * (strand+1)),19)
                y=Q(scale*((-1 if i==(strand+2)%(n-2)+1 else 0) * (strand+2)),23)
            else: raise ValueError(mode)
            row.append((x,y))
        out.append(tuple(row))
    return tuple(out)


def build_movie(states,controls):
    movie={}
    for strand,name in enumerate(("A","B","C")):
        p0,p1=states["before"][name],states["after"][name]
        assert len(p0)==len(p1)==len(controls[strand])
        movie[name]=tuple(poly_point(a,b,q) for a,b,q in zip(p0,p1,controls[strand]))
    return movie


@lru_cache(maxsize=500000)
def orient_polys(a,b,c,d):
    return (orient(a,b,c),orient(a,b,d),orient(c,d,a),orient(c,d,b))


@lru_cache(maxsize=500000)
def poly_qq(expr):
    """Cached exact QQ polynomial conversion; returns immutable-by-convention Poly."""
    return sp.Poly(expr,T,domain=sp.QQ)

@lru_cache(maxsize=200000)
def isolated_real_roots(expr, eps):
    """Memoized exact rational isolators; cache key includes polynomial and precision."""
    return tuple(poly_qq(expr).intervals(eps=eps))

def root_diagnostic(expr):
    p=poly_qq(expr)
    if p.is_zero:
        return {"kind":"identically_zero"}
    intervals=isolated_real_roots(expr,sp.Rational(1,10**8))
    inside=[]
    for (lo,hi),mult in intervals:
        if hi<=0 or lo>=1:
            continue
        inside.append({"lo":str(lo),"hi":str(hi),"multiplicity":mult})
    return {"kind":"isolated_roots","intervals":inside}


@lru_cache(maxsize=500000)
def sign_at_isolated_root(expr, root_poly, lo, hi):
    """Exact sign of expr at the unique root of root_poly in [lo,hi]."""
    q=poly_qq(expr)
    p=poly_qq(root_poly)
    if q.is_zero:
        return 0
    g=sp.gcd(p,q)
    if g.degree()>0 and g.count_roots(lo,hi)>0:
        return 0
    # Refine the isolator until q has no zero in it; then its sign is constant.
    a,b=lo,hi
    for _ in range(160):
        if q.count_roots(a,b)==0:
            return int(sp.sign(q.eval((a+b)/2)))
        mid=(a+b)/2
        left_roots=p.count_roots(a,mid)
        if left_roots==1:
            b=mid
        else:
            a=mid
    raise ArithmeticError("could not separate sign at algebraic root")


def classify_orientation_root(movie,left,right,i,j,k):
    """Classify every isolated root by exact segment parameters."""
    A,B=movie[left][i],movie[left][i+1]
    C,D=movie[right][j],movie[right][j+1]
    vals=orient_polys(A,B,C,D)
    root_poly=poly_qq(vals[k])
    roots=[]
    for (lo,hi),mult in isolated_real_roots(vals[k],sp.Rational(1,10**12)):
        if hi<=0 or lo>=1:
            continue
        signs=tuple(sign_at_isolated_root(v,root_poly.as_expr(),lo,hi) for v in vals)
        endpoint_tests=[]
        for endpoint_name,P,Qp,R in (("C",C,A,B),("D",D,A,B),("A",A,C,D),("B",B,C,D)):
            vx=sp.expand(R[0]-Qp[0]); vy=sp.expand(R[1]-Qp[1])
            wx=sp.expand(P[0]-Qp[0]); wy=sp.expand(P[1]-Qp[1])
            den=sp.expand(vx*vx+vy*vy)
            num=sp.expand(wx*vx+wy*vy)
            sn=sign_at_isolated_root(num,root_poly.as_expr(),lo,hi)
            sd=sign_at_isolated_root(den,root_poly.as_expr(),lo,hi)
            se=sign_at_isolated_root(den-num,root_poly.as_expr(),lo,hi)
            inside=sd>0 and sn>=0 and se>=0
            strict=sd>0 and sn>0 and se>0
            endpoint_tests.append({"point":endpoint_name,"num_sign":sn,
                "den_sign":sd,"den_minus_num_sign":se,
                "inside_closed_segment":inside,"inside_open_segment":strict})
        hits=[x["point"] for x in endpoint_tests if x["inside_closed_segment"]]
        strict_hits=[x["point"] for x in endpoint_tests if x["inside_open_segment"]]
        left_interior=[p for p in strict_hits if p in ("C","D")]
        right_interior=[p for p in strict_hits if p in ("A","B")]
        if left_interior and right_interior:
            classification="segment-segment-contact";benign=False
        elif strict_hits:
            classification="vertex-interior-segment-contact";benign=False
        elif hits:
            classification="vertex-endpoint-contact";benign=False
        else:
            classification="supporting-line-alignment-outside-segments";benign=True
        roots.append({"interval":[str(lo),str(hi)],"root_polynomial":str(root_poly.as_expr()),"multiplicity":mult,
            "four_orientation_signs":signs,"endpoint_parameters":endpoint_tests,
            "classification":classification,"certified_contacts":hits,"benign":benign})
    return roots

def compare_isolated_events(left, right):
    """Compare event times by refining rational isolators, never by midpoint."""
    if "interval" not in left or "interval" not in right:
        return 0
    a,b=map(sp.Rational,left["interval"])
    c,d=map(sp.Rational,right["interval"])
    p=sp.Poly(sp.sympify(left["root_polynomial"]),T,domain=sp.QQ)
    q=sp.Poly(sp.sympify(right["root_polynomial"]),T,domain=sp.QQ)
    lo,hi=max(a,c),min(b,d)
    common=sp.gcd(p,q)
    same_root=lo<=hi and common.degree()>0 and common.count_roots(lo,hi)>0
    if same_root:
        return 0
    for _ in range(256):
        if b<c: return -1
        if d<a: return 1
        if b-a >= d-c:
            mid=(a+b)/2
            if p.count_roots(a,mid)==1: b=mid
            else: a=mid
        else:
            mid=(c+d)/2
            if q.count_roots(c,mid)==1: d=mid
            else: c=mid
    raise ArithmeticError("distinct event roots could not be ordered by rational isolation")


def audit_candidate(movie):
    report={"orientation_polynomials":0,"root_free":0,"all_events":[],
            "failures":[],"first_failure":None}
    def inspect_pair(kind,left,right,i,j,A,B,C,D):
        vals=orient_polys(A,B,C,D)
        for k,p in enumerate(vals):
            report["orientation_polynomials"]+=1
            poly=sp.Poly(p,T,domain=sp.QQ)
            if poly.is_zero:
                event={"kind":kind,"pair":[left,right],"segments":[i,j],
                       "determinant":k,"classification":"identically-collinear","benign":False}
                report["all_events"].append(event);report["failures"].append(event)
                continue
            roots=classify_orientation_root(movie,left,right,i,j,k)
            if not roots: report["root_free"]+=1
            for root in roots:
                event={"kind":kind,"pair":[left,right],"segments":[i,j],
                       "determinant":k,**root}
                report["all_events"].append(event)
                if not root["benign"]: report["failures"].append(event)
    for left,right in PAIRS:
        for i in range(len(movie[left])-1):
            for j in range(len(movie[right])-1):
                inspect_pair("inter",left,right,i,j,movie[left][i],movie[left][i+1],
                    movie[right][j],movie[right][j+1])
    for name,P in movie.items():
        for i in range(len(P)-1):
            for j in range(i+2,len(P)-1):
                inspect_pair("self",name,name,i,j,P[i],P[i+1],P[j],P[j+1])
    for name,P in movie.items():
        for i in range(len(P)-1):
            dx=sp.expand(P[i+1][0]-P[i][0])
            dy=sp.expand(P[i+1][1]-P[i][1])
            length=sp.expand(dx*dx+dy*dy)
            lp=sp.Poly(length,T,domain=sp.QQ)
            if lp.is_zero or lp.count_roots(0,1):
                event={"kind":"edge-collapse","strand":name,"segment":i,
                       "classification":"segment-degeneration","benign":False}
                report["all_events"].append(event);report["failures"].append(event)
        for i in range(1,len(P)-1):
            turn=orient(P[i-1],P[i],P[i+1]);tp=sp.Poly(turn,T,domain=sp.QQ)
            if tp.is_zero or tp.count_roots(0,1):
                event={"kind":"consecutive-collinearity","strand":name,"vertex":i,
                       "classification":"consecutive-edge-degeneration","benign":False}
                report["all_events"].append(event);report["failures"].append(event)
    report["failures"].sort(key=cmp_to_key(compare_isolated_events))
    report["failure_counts"]={}
    for event in report["failures"]:
        category=event.get("classification","unclassified")
        report["failure_counts"][category]=report["failure_counts"].get(category,0)+1
    report["first_failure"]=report["failures"][0] if report["failures"] else None
    report["benign_alignments"]=sum(1 for e in report["all_events"]
        if e.get("classification")=="supporting-line-alignment-outside-segments")
    report["pass"]=not report["failures"]
    return report

def verify_cache_equivalence(states,counts):
    """Compare cached and uncached exact reports on a known legacy candidate."""
    global sign_at_isolated_root
    controls=candidate_vectors(counts,1,"zero")
    movie=build_movie(states,controls)
    cached=sign_at_isolated_root
    cached.cache_clear()
    cached_report=audit_candidate(movie)
    sign_at_isolated_root=cached.__wrapped__
    try:
        uncached_report=audit_candidate(movie)
    finally:
        sign_at_isolated_root=cached
    assert cached_report==uncached_report, "memoized sign results changed exact candidate report"
    print("CACHE_EQUIVALENCE: PASS; legacy zero-control report identical; events=",len(cached_report["all_events"]),"failures=",len(cached_report["failures"]))
    cached.cache_clear()


def profile_known_candidate(states,counts):
    """Profile exact phases on one established candidate; no sampling or pruning."""
    import cProfile, pstats, io
    movie=build_movie(states,candidate_vectors(counts,0,"zero"))
    profiler=cProfile.Profile()
    profiler.enable()
    report=audit_candidate(movie)
    profiler.disable()
    stream=io.StringIO()
    stats=pstats.Stats(profiler,stream=stream).strip_dirs().sort_stats("cumulative")
    stats.print_stats(35)
    print("PROFILE_KNOWN_CANDIDATE pass=",report["pass"],"events=",len(report["all_events"]),"failures=",len(report["failures"]))
    print("PROFILE_PHASES cProfile cumulative (exact full candidate):")
    print(stream.getvalue())
    return report

def main():
    import json
    from collections import Counter
    states=load_states()
    counts=tuple(len(states["before"][name]) for name in ("A","B","C"))
    print("Common subdivision vertices per strand:",counts)
    print("Candidate family: affine interpolation + t(1-t)Q_i(t), rational Q_i")
    verify_cache_equivalence(states,counts)
    profile_known_candidate(states,counts)
    configs=[(degree,mode,scale) for degree in (1,2,3)
             for mode in ("independent","sparse") for scale in (1,3,7,11)]
    passed=[]
    for degree,mode,scale in configs:
        controls=polynomial_candidate_vectors(counts,degree,scale,mode)
        movie=build_movie(states,controls)
        started=perf_counter()
        report=audit_candidate(movie)
        elapsed=perf_counter()-started
        print(f"CANDIDATE degree={degree} mode={mode} scale={scale} seconds={elapsed:.3f} cache={sign_at_isolated_root.cache_info()} pass={report['pass']} "
              f"polynomials={report['orientation_polynomials']} "
              f"root_free={report['root_free']} failures_by_type={report['failure_counts']} "
              f"first_failure={report['first_failure']}")
        if report["pass"]: passed.append((degree,mode,scale,report))
    print("CANDIDATES_TESTED:",len(configs))
    print("CANDIDATES_PASSED:",len(passed))
    print("Scope: exact Sturm root counts for orientation determinants on (0,1),")
    print("with exact incidence classification at the first inter-strand failure.")
    print("A pass would certify no inter-strand segment contacts, no nonadjacent")
    print("self-intersections, and no collinear consecutive triples in this family.")
    print("The fixed vertical levels preserve over/under order whenever projected")
    print("crossings persist; a separate endpoint crossing census remains required.")
    print("A failed bounded search is not an impossibility or minimality proof.")
    legacy_configs=[("zero",0),("alternating",1),("alternating",2),
        ("linear",1),("quadratic",1),("quadratic",2),
        ("independent",1),("independent",2),("independent",4),
        ("sparse",1),("sparse",2),("sparse",4)]
    legacy_passed=0
    for mode,scale in legacy_configs:
        started=perf_counter()
        report=audit_candidate(build_movie(states,candidate_vectors(counts,scale,mode)))
        elapsed=perf_counter()-started
        print(f"LEGACY mode={mode} scale={scale} seconds={elapsed:.3f} cache={sign_at_isolated_root.cache_info()} pass={report['pass']} "
              f"events={len(report['all_events'])} benign={report['benign_alignments']} "
              f"failures={len(report['failures'])} failures_by_type={report['failure_counts']} "
              f"first_failure={report['first_failure']}")
        legacy_passed+=int(report["pass"])
    print("LEGACY_CANDIDATES_TESTED:",len(legacy_configs))
    print("LEGACY_CANDIDATES_PASSED:",legacy_passed)
    print("AH.7.894 RUN 30 TARGET SELECTED: DIRECTED B4-normal-C6")
    print("DIRECTED CONTROL: normal B[4] shift against C[6]; targeted determinant orient(C6,C7,B4).")
    controls=directed_normal_B4_to_C6(states,1)
    movie=build_movie(states,controls)
    started=perf_counter()
    targeted=audit_candidate(movie)
    elapsed=perf_counter()-started
    print(f"DIRECTED B4-normal-C6 scale=1 seconds={elapsed:.3f} pass={targeted['pass']} "
          f"polynomials={targeted['orientation_polynomials']} root_free={targeted['root_free']} "
          f"benign={targeted['benign_alignments']} events={len(targeted['all_events'])} "
          f"failures={len(targeted['failures'])} failures_by_type={targeted['failure_counts']}")
    print("DIRECTED B4-normal-C6 first_rejecting_event_json:",json.dumps(targeted["first_failure"],sort_keys=True,default=str))
    print("DIRECTED B4-normal-C6 category_counts:",json.dumps(targeted["failure_counts"],sort_keys=True))
    print("DIRECTED B4-normal-C6 rejecting_events_json:",json.dumps(targeted["failures"],sort_keys=True,default=str))


    print("AH.7.894 RUN 31 TARGET SELECTED: DIRECTED B4-combined-C6")
    # One analytically directed control, not a grid: tangential coefficient 1,
    # normal coefficient 1000. Exact determinant positivity is checked below.
    controls=directed_combined_B4_C6(states,Q(1000),Q(1))
    movie=build_movie(states,controls)
    # Explicit target polynomial F + 1000*t*(1-t)*||C7-C6||^2.
    c0=states["before"]["C"][6]; c1=states["after"]["C"][6]
    d0=states["before"]["C"][7]; d1=states["after"]["C"][7]
    C=poly_point(c0,c1,((Q(0),),(Q(0),)))
    D=poly_point(d0,d1,((Q(0),),(Q(0),)))
    B=movie["B"][4]
    F=orient(C,D,B)
    ux=sp.expand(D[0]-C[0]); uy=sp.expand(D[1]-C[1])
    target=sp.expand(F+T*(1-T)*sp.Rational(1000)*(ux*ux+uy*uy))
    target_poly=poly_qq(target)
    target_positive=(target_poly.count_roots(0,1)==0 and
                     target_poly.eval(sp.Rational(1,2))>0)
    print("DIRECTED B4-combined-C6 exact_target_condition:",
          "F+1000*t*(1-t)*||C7-C6||^2 > 0 on (0,1)",
          "poly=",target_poly.as_expr(),
          "roots_in_(0,1)=",target_poly.count_roots(0,1),
          "positive_at_half=",target_poly.eval(sp.Rational(1,2))>0,
          "condition_pass=",target_positive)
    started=perf_counter()
    combined=audit_candidate(movie)
    elapsed=perf_counter()-started
    print(f"DIRECTED B4-combined-C6 normal=1000 tangent=1 seconds={elapsed:.3f} "
          f"target_condition={target_positive} pass={combined['pass']} "
          f"events={len(combined['all_events'])} benign={combined['benign_alignments']} "
          f"failures={len(combined['failures'])} failures_by_type={combined['failure_counts']}")
    print("DIRECTED B4-combined-C6 first_rejecting_event_json:",
          json.dumps(combined["first_failure"],sort_keys=True,default=str))
\n    print("DIRECTED CONTROL: normal D-shift against AB; targeted condition F_D(t*) != 0.")
    controls=directed_normal_D_to_AB(states,1)
    movie=build_movie(states,controls)
    started=perf_counter()
    report=audit_candidate(movie)
    elapsed=perf_counter()-started
    print(f"DIRECTED normal-D scale=1 seconds={elapsed:.3f} cache={sign_at_isolated_root.cache_info()} pass={report['pass']} "
          f"polynomials={report['orientation_polynomials']} "
          f"root_free={report['root_free']} benign={report['benign_alignments']} "
          f"events={len(report['all_events'])} failures={len(report['failures'])} "
          f"failures_by_type={report['failure_counts']}")
    import json
    from collections import Counter
    all_categories=Counter(e.get("classification","unclassified") for e in report["all_events"])
    benign_categories=Counter(e.get("classification","unclassified") for e in report["all_events"] if e.get("benign"))
    print("DIRECTED all_event_categories:",dict(sorted(all_categories.items())))
    print("DIRECTED benign_event_categories:",dict(sorted(benign_categories.items())))
    print("DIRECTED first_rejecting_event_json:",json.dumps(report["first_failure"],sort_keys=True,default=str))
    print("DIRECTED rejecting_events_json:",json.dumps(report["failures"],sort_keys=True,default=str))


if __name__=="__main__":
    main()

# CI trigger: exact bounded candidate batch 1.

# Re-run after per-strand subdivision cardinality fix.

# Re-run with exact isolating intervals for first failing determinant.

# Re-run: include isolating intervals in diagnostic output.

# AH.7.894 exact incidence classifier rerun.

# Re-run with explicit endpoint-incidence classification labels.
