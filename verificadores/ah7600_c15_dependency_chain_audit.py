#!/usr/bin/env python3
"""AH.7.600-C15: dependency and syntax audit for AH.594–AH.599."""
import ast
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
TARGETS=[
 "verificadores/ah7594_c15_support_line_translation_quotient.py",
 "verificadores/ah7595_c15_support_equivalence_axioms.py",
 "verificadores/ah7596_c15_support_class_interval_unions.py",
 "verificadores/ah7597_c15_affine_interval_union_invariance.py",
 "verificadores/ah7598_c15_affine_interval_union_transport.py",
 "verificadores/ah7599_c15_affine_involution_segment_data.py",
]

def main():
 graph={}
 errors=[]
 for rel in TARGETS:
  path=ROOT/rel
  if not path.is_file():
   errors.append(f"missing target: {rel}")
   continue
  try: tree=ast.parse(path.read_text(encoding="utf-8"),filename=rel)
  except SyntaxError as exc:
   errors.append(f"syntax error {rel}:{exc.lineno}: {exc.msg}")
   continue
  deps=[]
  for node in ast.walk(tree):
   if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr=="run_path" and node.args:
    arg=node.args[0]
    if isinstance(arg,ast.Call) and isinstance(arg.func,ast.Name) and arg.func.id=="str" and arg.args:
     arg=arg.args[0]
    if isinstance(arg,ast.BinOp) and isinstance(arg.right,ast.Constant) and isinstance(arg.right.value,str):
     dep=arg.right.value
     if dep.startswith("verificadores/"):
      deps.append(dep)
      if not (ROOT/dep).is_file():errors.append(f"{rel} imports missing {dep}")
  graph[rel]=sorted(set(deps))
 for rel,deps in graph.items():
  print(f"{rel}: {len(deps)} local run_path dependencies")
  for dep in deps:print(f"  -> {dep}")
 if errors:
  for e in errors:print("ERROR:",e)
  raise SystemExit(1)
 print("PASS: AH.594–AH.599 files parse and every literal local run_path dependency exists.")
 print("This is a repository dependency/syntax audit, not a mathematical validation of the imported algorithms.")

if __name__=="__main__":main()
