#!/usr/bin/env python3
"""Reconstruct the exact Stage 583-S candidate set for Stage 583-T."""
from pathlib import Path
source = Path("scripts/borromean_stage583q_prepare_candidates.py").read_text()
source = source.replace("stage583q_inputs.txt", "stage583t_inputs.txt")
exec(compile(source, "borromean_stage583q_prepare_candidates.py", "exec"))
