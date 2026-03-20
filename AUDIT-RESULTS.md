Qualtrics Builder — Audit Results

Summary

- Core functionality works: a Python generator builds valid Qualtrics QSF JSON and the builder script produces multiple themed surveys.
- The code is present but misfiled as .txt; templates and outputs live alongside source, making the folder cluttered.

Core Scripts

- tools/qualtrics-builder/Module_Qualtrics_Builder_py.txt
  - Should be: `qualtrics_builder/qsf_generator.py`.
  - Contains class `QSFGenerator` with methods to add MC/TE/DB/Matrix questions and export QSF JSON.
  - Ensures `STAT` element is last, and appends SQ elements to a fixed Default block (`BL_8cvoCOLsAjxx03A`).

- tools/qualtrics-builder/script_survey_builder.txt
  - Should be: `qualtrics_builder/builders/build_all_surveys.py`.
  - Imports `QSFGenerator` and defines 5 builds: Political Attitudes; Occupation & Immigration (Q17–28); Immigration & Workforce (Q29–47); Automation Risk; Friends & Politics (Q78–87).
  - Writes `.qsf` files for each.

Supporting/Relevant Files

- JSON templates (e.g., `Survey-Template-v2.json`, `Minimal-Survey.json`, `V1-Working-Template*.json`)
  - Reference structures and fixtures; useful for regression checks and examples.

- QSF exports (e.g., `generated_survey.qsf`, `Minimal-Survey*.qsf`, `Survey-qXX-to-YY.qsf`, `Final-Files/*.qsf`)
  - Output artifacts; not source code.

- Question-Dictionary.txt
  - Python-like dict of question metadata (blocks/arms/labels). Should be converted to `.py` or `.json` and optionally wired into builders.

- Automation of Qualtrics Survey Programming.docx
  - Documentation; keep under a docs folder.

Proposed Folder Structure

```
tools/qualtrics-builder/
  README.md                       # Quickstart + usage
  pyproject.toml or setup.cfg     # Optional packaging later
  qualtrics_builder/
    __init__.py
    qsf_generator.py              # from Module_Qualtrics_Builder_py.txt
    builders/
      __init__.py
      build_all_surveys.py        # from script_survey_builder.txt
    data/
      templates/
        Survey-Template-v2.json
        Minimal-Survey.json
        V1-Working-Template.json
        V1-Working-Template new.json
      metadata/
        question_dictionary.py    # from Question-Dictionary.txt (converted) or .json
    docs/
      automation_of_qualtrics_survey_programming.docx
  examples/
    outputs/
      generated_survey.qsf
      Minimal-Survey*.qsf
      Survey-q*.qsf
      Final-Files/*.qsf           # move entire folder here or flatten
  scripts/
    generate_all.sh               # optional shell wrapper
```

Immediate Cleanups (High Value, Low Effort)

- Rename files to proper extensions and module paths:
  - `Module_Qualtrics_Builder_py.txt` → `qualtrics_builder/qsf_generator.py`
  - `script_survey_builder.txt` → `qualtrics_builder/builders/build_all_surveys.py`
  - `Question-Dictionary.txt` → `qualtrics_builder/data/metadata/question_dictionary.py` (or JSON)

- Move artifacts and templates out of the source root:
  - All `.qsf` outputs → `examples/outputs/`
  - All template `.json` → `qualtrics_builder/data/templates/`
  - `Final-Files/` → under `examples/outputs/Final-Files/` (or merge into outputs/)

Suggested Enhancements

- Add a CLI entry point to run builders, e.g., `python -m qualtrics_builder.builders.build_all_surveys` or `qb build all`.
- Parameterize block IDs instead of hardcoding `BL_8cvoCOLsAjxx03A` (or auto-detect from base template).
- Add minimal tests that load generator output and assert structure invariants:
  - `STAT` last; `SQ` count matches questions; default block contains all QIDs.
- Wire the question dictionary to drive builders (labels, numbering, arms) to reduce duplication.
- Optionally add type hints and docstrings for the builder functions.

Conclusion

- The core generator script is functional and the survey builder script demonstrates correct usage. The main work is organizational: rename/move files into a coherent Python package layout and separate templates/outputs from source. After restructuring, it will be straightforward to extend with a CLI, tests, and template-driven builds.

