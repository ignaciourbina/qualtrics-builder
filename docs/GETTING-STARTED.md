# Getting Started with Qualtrics Builder

This guide shows two ways to generate Qualtrics surveys (.qsf):

1) Template-driven (recommended): Load a validated exported QSF and extend it while preserving structure.
2) Generator-driven: Build a fresh survey from scratch with `QSFGenerator`.

The template-driven path mirrors Qualtrics’ exports and avoids subtle import errors.

## Prerequisites

- Python 3.10+
- No external packages required (uses standard library)
- A validated exported QSF placed in `tools/qualtrics-builder/qualtrics-exported-files/` (e.g., `AGI_Survey.qsf`)

## Folder Map (essentials)

- `qualtrics_builder/template_loader.py` — Load exported QSFs, add blocks/questions safely
- `qualtrics_builder/qsf_generator.py` — Lower-level generator (fresh surveys)
- `scripts/replicate_and_extend.py` — Worked example (replicate + extend)
- `scripts/validate_qsf.py` — Structural checks
- `surveys/.../build_onboarding_qsf.py` — Real survey example (BPE Lab RA onboarding)

## Worked Example: Replicate + Extend

1) Export a known-good QSF from Qualtrics and place it at:

```
tools/qualtrics-builder/qualtrics-exported-files/AGI_Survey.qsf
```

2) Run the script to write two outputs in the project root:

```
python tools/qualtrics-builder/scripts/replicate_and_extend.py
```

You get:
- `AGI_Survey_replicated.qsf` — exact structure as the export (import this to verify)
- `AGI_Survey_extended.qsf` — adds a new block and two test questions (MC + TE)

3) Import the QSF into Qualtrics (Projects → Create from QSF).

Tip: If you want to target a specific block, adapt the script to find it by `Description` and pass its ID into `add_*_question`.

## API (Template Loader)

```
from qualtrics_builder.template_loader import QSFTemplate

tpl = QSFTemplate.from_file("qualtrics-exported-files/YourExport.qsf")

# List blocks
for b in tpl.list_blocks():
    print(b["Description"], b["ID"])  # e.g., "Default", "Consent", etc.

# Add questions (inserted before STAT; QC auto-updated)
blk_id = (tpl.get_default_block() or {}).get("ID")
tpl.add_db_question(blk_id, "Welcome intro…", data_export_tag="intro")
tpl.add_mc_question(blk_id, "Pick one", ["A","B","C"], data_export_tag="pick_one")
tpl.add_te_question(blk_id, "Your thoughts:", data_export_tag="thoughts")

# Save (minified or pretty)
tpl.save("my_survey.qsf", pretty=False)
```

Notes:
- MC ChoiceOrder uses string IDs ("1", "2", …) and includes a Randomization object compatible with exports.
- TE/DB questions include `QuestionText_Unsafe` to match Qualtrics exports.
- `QC` (question count) is updated automatically.
- `STAT` remains last in `SurveyElements`.

## Example: BPE Lab RA Onboarding Survey

To build a multi-block onboarding survey with an intro, labeled scales, and task preferences:

```
python tools/qualtrics-builder/surveys/bpe-lab-ra-onboarding/build_onboarding_qsf.py
```

This writes `bpe_lab_ra_onboarding.qsf` in the project root.

Highlights:
- Intro block (DB) welcoming RAs and framing the goals
- Background, writing, research tools, coding/data, task preferences, and comms blocks
- Labeled 1–5 scales (e.g., "1 – Not comfortable" … "5 – Very comfortable")
- Expanded checklists for writing experience, database usage, and outreach tasks

## Demo Set

```
python -m qualtrics_builder.builders.build_all_surveys
```

Writes several `.qsf` files at the project root.

## Validate Structure

```
python tools/qualtrics-builder/scripts/validate_qsf.py
```

Checks that `STAT` is last, `SQ` count matches, and the default block includes all questions.

## Common Pitfalls (and fixes we handle)

- Missing/incorrect `QC` (question count) → we update it per added SQ.
- `STAT` not last → we insert new SQs before `STAT`.
- `ChoiceOrder` integers vs strings → we use strings to match exports.
- Absent `Randomization` keys on MC → we include a compatible default structure.
- Block vs Flow alignment → when creating new blocks, also append Flow entries.

## Next Steps

- Build a tiny CLI to run common tasks (replicate, extend, validate).
- Add support for more question types: sliders, matrices with SACH/SAVR variants.
- Optional: convert Question Dictionary into a driver for bulk composition.
