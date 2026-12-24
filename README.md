# feynman-method

An interactive Feynman Method skill package for auditing research explanations, centered on chronic wound area measurement.

## Contents

- `SKILL.md`: Trigger metadata and tutor workflow.
- `references/wound-measurement-checks.md`: Domain checklist for 2D vs. 3D area, error types, and calibration.
- `scripts/audit_feynman.py`: Lightweight rubric linter for drafts and transcripts.
- `examples/wound-measurement-transcript.md`: Sample tutoring exchange.

## Usage

python .\scripts\audit_feynman.py .\examples\wound-measurement-transcript.md

## Limitation

`audit_feynman.py` only checks surface cues (banned jargon terms, comparison phrases, gap/error keywords, and question marks). It does not verify clinical accuracy or statistical validity.
