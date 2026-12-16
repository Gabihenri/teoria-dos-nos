#!/usr/bin/env python3
"""Reconstruct the same 612 Stage 583-F candidates for Stage 583-BE."""
from pathlib import Path
source=Path("scripts/borromean_stage583bd_prepare_candidates.py").read_text()
source=source.replace("stage583bd_inputs.txt","stage583be_inputs.txt")
exec(compile(source,"borromean_stage583bd_prepare_candidates.py","exec"))
