"""
Replicate an exported QSF file and optionally append a few diverse questions,
then write to examples/outputs for import testing.

Usage:
  python tools/qualtrics-builder/scripts/replicate_and_extend.py
"""

from pathlib import Path
import json
import random
import string
from qualtrics_builder.template_loader import QSFTemplate


def outputs_dir() -> Path:
    # Use the qualtrics-builder project root for outputs
    root = Path(__file__).resolve().parents[2]
    root.mkdir(parents=True, exist_ok=True)
    return root


def main():
    root = Path(__file__).resolve().parents[2]
    src = root / "qualtrics-exported-files" / "AGI_Survey.qsf"
    out = outputs_dir()

    # 1) Exact replication (byte formatting may differ; structure preserved)
    tpl = QSFTemplate.from_file(str(src))
    tpl.save(str(out / "AGI_Survey_replicated.qsf"), pretty=False)

    # 2) Extended: create a new "test-block" and append questions to it
    tpl2 = QSFTemplate.from_file(str(src))

    # Generate a Qualtrics-like Block ID and Flow ID
    def new_block_id():
        token = ''.join(random.choices(string.ascii_letters + string.digits, k=14))
        return f"BL_{token}"

    def next_flow_id(elements):
        max_num = 1
        for el in elements:
            if el.get("Element") == "FL":
                flow = el.get("Payload", {}).get("Flow", [])
                for f in flow:
                    fid = f.get("FlowID", "")
                    if fid.startswith("FL_"):
                        try:
                            n = int(fid.split("_")[1])
                            if n > max_num:
                                max_num = n
                        except Exception:
                            pass
        return f"FL_{max_num + 1}"

    data = tpl2.to_dict()
    survey_id = data["SurveyEntry"]["SurveyID"]
    bl_el = next(e for e in data["SurveyElements"] if e.get("Element") == "BL")
    blocks = bl_el["Payload"]

    # Create the new block structure
    test_block_id = new_block_id()
    test_block = {
        "Type": "Standard",
        "SubType": "",
        "Description": "test-block",
        "ID": test_block_id,
        "BlockElements": [],
    }
    blocks.append(test_block)

    # Add to Flow at the end as a new Standard entry
    fl_el = next(e for e in data["SurveyElements"] if e.get("Element") == "FL")
    flow_list = fl_el["Payload"].setdefault("Flow", [])
    flow_list.append({
        "Type": "Standard",
        "ID": test_block_id,
        "FlowID": next_flow_id(data["SurveyElements"]),
        "Autofill": [],
    })

    # Write back the modified skeleton into tpl2 and add questions into the new block
    tpl2.data = data
    tpl2.elements = tpl2.data.get("SurveyElements", [])
    # MC
    tpl2.add_mc_question(test_block_id, "Test MC: pick one", ["A", "B", "C"], data_export_tag="test_mc_1")
    # TE
    tpl2.add_te_question(test_block_id, "Test TE: enter any text", data_export_tag="test_te_1")

    tpl2.save(str(out / "AGI_Survey_extended.qsf"), pretty=False)
    print("Wrote:")
    print(" -", out / "AGI_Survey_replicated.qsf")
    print(" -", out / "AGI_Survey_extended.qsf")


if __name__ == "__main__":
    main()
