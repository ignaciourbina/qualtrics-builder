# Qualtrics Builder (prototype)

High-level Python helpers to generate Qualtrics QSF surveys programmatically.

## Layout

- `qualtrics_builder/qsf_generator.py`: Core `QSFGenerator` for building QSF JSON.
- `qualtrics_builder/template_loader.py`: Load a validated exported QSF and append questions/blocks safely (recommended path for imports).
- `qualtrics_builder/builders/build_all_surveys.py`: Demo builders that compose five surveys and write `.qsf` files to the project root (`tools/qualtrics-builder/`).
- `qualtrics_builder/data/templates/`: JSON templates/fixtures, if needed.
- `qualtrics_builder/data/metadata/question_dictionary.py`: Optional metadata mapping for labels/blocks.
- `scripts/`: Utilities (replicate/extend, validate).
- `surveys/`: Project-specific survey builders (e.g., BPE Lab RA onboarding).

## Quickstart

- Run all example surveys and write outputs to the working directory:

1) Recommended: Start from an exported QSF and extend it

- Place a validated export in `tools/qualtrics-builder/qualtrics-exported-files/` (e.g., `AGI_Survey.qsf`).
- Run the replicate/extend helper:

```
python tools/qualtrics-builder/scripts/replicate_and_extend.py
```

This writes `AGI_Survey_replicated.qsf` and `AGI_Survey_extended.qsf` to the project root, preserving metadata and adding a test block with new questions.

2) Build the BPE Lab RA onboarding survey

```
python tools/qualtrics-builder/surveys/bpe-lab-ra-onboarding/build_onboarding_qsf.py
```

Writes `bpe_lab_ra_onboarding.qsf` to the project root.

3) Demo surveys (polyglot example set)

```
python -m qualtrics_builder.builders.build_all_surveys
```

Writes several `.qsf` files to the project root.

- Use the generator directly:

```
from qualtrics_builder.qsf_generator import QSFGenerator

g = QSFGenerator(survey_name="My Survey")
g.add_mc_question("Example MC?", ["A", "B", "C"]) 
g.add_te_question("Open response")
open("my_survey.qsf", "w").write(g.get_qsf_json(indent=2))
```

## Notes

- When using `QSFGenerator` directly, the default block ID is assumed (`BL_8cvoCOLsAjxx03A`). For robust imports, prefer `QSFTemplate` with a validated export.
- Legacy `.qsf` artifacts live in this folder; keep them or archive as desired. Templates are under `qualtrics_builder/data/templates/`.

## Next Steps

- Move templates (`*.json`) into `qualtrics_builder/data/templates/`.
- Add CLI entry and minimal tests that assert STAT-last and valid SQ composition.
 - A lightweight validator is available: `python tools/qualtrics-builder/scripts/validate_qsf.py`.

## Getting Started (full)

See `tools/qualtrics-builder/docs/GETTING-STARTED.md` for a worked example (replicate + extend) and an API overview.
