#!/usr/bin/env python3
"""Prepare the exact same 612 candidates for Stage 583-BG."""
from pathlib import Path
source=Path("scripts/borromean_stage583q_prepare_candidates.py").read_text()
source=source.replace("stage583q_inputs.txt","stage583bg_inputs.txt")
exec(compile(source,"borromean_stage583q_prepare_candidates.py","exec"))
