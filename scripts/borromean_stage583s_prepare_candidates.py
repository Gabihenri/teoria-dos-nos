#!/usr/bin/env python3
"""Stage 583-S input adapter using the audited Stage 583-Q candidate construction."""
from pathlib import Path
source = Path("scripts/borromean_stage583q_prepare_candidates.py").read_text()
source = source.replace('stage583q_inputs.txt', 'stage583s_inputs.txt')
exec(compile(source, "stage583q_prepare_candidates.py", "exec"))
