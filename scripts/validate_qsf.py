"""
Lightweight validation script for QSFGenerator outputs.

Checks:
- STAT element is last in SurveyElements
- Number of SQ elements equals number of questions added
- Default block contains all added QIDs

Run:
  python tools/qualtrics-builder/scripts/validate_qsf.py
or from repo root:
  python -m scripts.validate_qsf
"""

# Allow running from repo root or this folder by adding package root to sys.path
import sys
from pathlib import Path

pkg_root = Path(__file__).resolve().parents[1]  # tools/qualtrics-builder
if str(pkg_root) not in sys.path:
    sys.path.insert(0, str(pkg_root))

from qualtrics_builder.qsf_generator import QSFGenerator


def validate_basic_structure() -> None:
    g = QSFGenerator(survey_name="Validation Survey")

    qids = []
    qids.append(g.add_mc_question("MC?", ["A", "B"]))
    qids.append(g.add_te_question("Open?"))
    qids.append(g.add_db_question("Read this."))
    qids.append(g.add_matrix_question("Matrix?", ["Row1", "Row2"], ["1", "2", "3"]))

    data = g.get_qsf_data()

    # 1) STAT last
    last = data["SurveyElements"][ -1 ]
    assert last.get("Element") == "STAT", "STAT element is not last"

    # 2) SQ count equals number of questions
    sqs = [e for e in data["SurveyElements"] if e.get("Element") == "SQ"]
    assert len(sqs) == len(qids), "Mismatch between SQ count and added questions"

    # 3) Default block contains all QIDs
    bl = data["SurveyElements"][0]
    default_block = bl["Payload"][0]
    block_qids = [x.get("QuestionID") for x in default_block.get("BlockElements", []) if x.get("Type") == "Question"]
    for qid in qids:
        assert qid in block_qids, f"{qid} not found in default block"


if __name__ == "__main__":
    try:
        validate_basic_structure()
        print("OK: QSF basic structure valid (STAT last, SQ count, block contents)")
    except AssertionError as e:
        print(f"FAIL: {e}")
        raise
