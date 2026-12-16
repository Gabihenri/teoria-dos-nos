#!/usr/bin/env python3
"""Reconstruct the 612 Stage 583-F candidates for the nonabelian S5 Fox test."""
from pathlib import Path
source=Path("scripts/borromean_stage583q_prepare_candidates.py").read_text()
source=source.replace("stage583q_inputs.txt","stage583bd_inputs.txt")
exec(compile(source,"borromean_stage583q_prepare_candidates.py","exec"))
