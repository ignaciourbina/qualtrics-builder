"""
Builds the BPE Lab RA Onboarding survey as a Qualtrics QSF using a validated
exported template as a base (to preserve Qualtrics metadata/structure).

Output: examples/outputs/bpe_lab_ra_onboarding.qsf

Run:
  python tools/qualtrics-builder/surveys/bpe-lab-ra-onboarding/build_onboarding_qsf.py
"""

from pathlib import Path
import json
import random
import string
from typing import Dict
import sys

# Allow running without installing the package
_PKG_ROOT = Path(__file__).resolve().parents[2]
if str(_PKG_ROOT) not in sys.path:
    sys.path.insert(0, str(_PKG_ROOT))

from qualtrics_builder.template_loader import QSFTemplate


def package_root() -> Path:
    return Path(__file__).resolve().parents[2]


def outputs_dir() -> Path:
    # Use the qualtrics-builder project root for outputs
    out = package_root()
    out.mkdir(parents=True, exist_ok=True)
    return out


def new_block_id() -> str:
    token = "".join(random.choices(string.ascii_letters + string.digits, k=14))
    return f"BL_{token}"


def next_flow_id(elements) -> str:
    max_num = 1
    for el in elements:
        if el.get("Element") == "FL":
            for f in el.get("Payload", {}).get("Flow", []):
                fid = f.get("FlowID", "")
                if fid.startswith("FL_"):
                    try:
                        n = int(fid.split("_")[1])
                        max_num = max(max_num, n)
                    except Exception:
                        pass
    return f"FL_{max_num + 1}"


def reset_to_skeleton(tpl: QSFTemplate, survey_name: str) -> Dict:
    """Remove all SQs and blocks (keeping a Trash block), reset Flow, update name."""
    data = tpl.to_dict()

    # Update survey name
    data["SurveyEntry"]["SurveyName"] = survey_name

    # Remove all SQ elements
    elements = [e for e in data["SurveyElements"] if e.get("Element") != "SQ"]
    data["SurveyElements"] = elements

    # Reset Blocks: keep a Trash block and create an empty Default block
    bl_el = next(e for e in data["SurveyElements"] if e.get("Element") == "BL")
    bl_el["Payload"] = [
        {
            "Type": "Default",
            "Description": "Block-1",
            "ID": new_block_id(),
            "BlockElements": [],
        },
        {
            "Type": "Trash",
            "Description": "Trash / Unused Questions",
            "ID": new_block_id(),
            "BlockElements": [],
        },
    ]

    # Reset Flow to only include the Default block (we'll append our blocks next)
    fl_el = next(e for e in data["SurveyElements"] if e.get("Element") == "FL")
    default_block_id = bl_el["Payload"][0]["ID"]
    fl_el["Payload"]["Flow"] = [
        {"ID": default_block_id, "Type": "Block", "FlowID": "FL_2"},
    ]
    fl_el["Payload"]["Properties"] = {"Count": 2}

    # Reset QC to 0; STAT stays last automatically when saving via tpl
    qc_el = next(e for e in data["SurveyElements"] if e.get("Element") == "QC")
    qc_el["SecondaryAttribute"] = 0

    return data


def add_block(data: Dict, description: str) -> str:
    bl_el = next(e for e in data["SurveyElements"] if e.get("Element") == "BL")
    block_id = new_block_id()
    bl_el["Payload"].append(
        {
            "Type": "Standard",
            "SubType": "",
            "Description": description,
            "ID": block_id,
            "BlockElements": [],
        }
    )
    # Add to Flow
    fl_el = next(e for e in data["SurveyElements"] if e.get("Element") == "FL")
    fl_el["Payload"].setdefault("Flow", []).append(
        {"Type": "Standard", "ID": block_id, "FlowID": next_flow_id(data["SurveyElements"]), "Autofill": []}
    )
    return block_id


def build():
    pkg = package_root()
    base = pkg / "qualtrics-exported-files" / "AGI_Survey.qsf"
    out = outputs_dir()

    tpl = QSFTemplate.from_file(str(base))
    tpl.data = reset_to_skeleton(tpl, "BPE Lab RA Onboarding")
    tpl.elements = tpl.data.get("SurveyElements", [])

    # Intro in Default block
    bl_el = next(e for e in tpl.data["SurveyElements"] if e.get("Element") == "BL")
    default_block = bl_el["Payload"][0]
    default_block["Description"] = "Welcome"
    intro_block_id = default_block["ID"]
    intro_text = (
        "Welcome to the Political Science Department’s Behavioral Political Economy Lab! "
        "In this short onboarding survey, we’d like to gauge your skills, experiences, and interests "
        "so we can better match you with research assistant tasks across the lab. "
        "There are no right or wrong answers—please answer honestly so we can support your goals."
    )
    tpl.add_db_question(intro_block_id, intro_text, data_export_tag="intro")

    # Create section blocks
    blk_A = add_block(tpl.data, "A. Background & Motivation")
    blk_B = add_block(tpl.data, "B. Research & Writing Skills")
    blk_C = add_block(tpl.data, "C. Research Tools")
    blk_D = add_block(tpl.data, "D. Coding & Data Skills")
    blk_E = add_block(tpl.data, "E. Task Preferences")
    blk_F = add_block(tpl.data, "F. Communication & Outreach")

    # A. Background & Motivation
    tpl.add_te_question(blk_A, "Full Name", data_export_tag="full_name")
    tpl.add_te_question(blk_A, "Email", data_export_tag="email")
    tpl.add_mc_question(
        blk_A,
        "Year/Role",
        [
            "Freshman/1st year (UG)",
            "Sophomore (UG)",
            "Junior (UG)",
            "Senior (UG)",
            "Master’s",
            "PhD",
            "Other",
        ],
        data_export_tag="year_role",
    )
    tpl.add_te_question(
        blk_A,
        "What motivated you to participate in the Behavioral Political Economy Lab?",
        data_export_tag="motivation",
    )
    tpl.add_mc_question(
        blk_A,
        "Which areas interest you most? (select all that apply)",
        [
            "Cooperation & Social Dilemmas",
            "Communication, Persuasion & Messaging",
            "Institutions, Enforcement & Governance",
            "Climate, Environment & Collective Action",
            "Information, Misinformation & Trust",
            "Technology, AI & Political Economy",
            "Behavioral & Evolutionary Political Science",
            "Comparative Political Behavior",
            "Experimental Methods (Lab/Online)",
            "Survey Experiments & Measurement",
            "Policy Design, Public Goods & Regulation",
            "Data Science, Coding & Visualization",
            "Communication & Outreach (Plain-language summaries, recruiting)",
            "Other (please specify)",
        ],
        data_export_tag="interests",
        selector="MAVR",
    )
    tpl.add_te_question(blk_A, "If you selected ‘Other’, please specify:", data_export_tag="interests_other")

    # B. Research & Writing Skills
    tpl.add_mc_question(
        blk_B,
        "How confident are you in your academic writing skills?",
        [
            "1 – Not confident",
            "2",
            "3",
            "4",
            "5 – Very confident",
        ],
        data_export_tag="writing_confidence",
    )
    # Enjoyment of analytical/research writing
    tpl.add_mc_question(
        blk_B,
        "How much do you enjoy writing analytical/research reports?",
        [
            "1 – Do not enjoy",
            "2",
            "3",
            "4",
            "5 – Enjoy a lot",
        ],
        data_export_tag="writing_enjoy",
    )

    tpl.add_mc_question(
        blk_B,
        "Have you written any of the following? (select all that apply)",
        [
            "Short response paper (1–3 pages)",
            "Research design memo (methods/measurement)",
            "Literature review",
            "Empirical paper with bibliography",
            "Policy memo / policy brief",
            "IRB-related materials (e.g., protocol, consent)",
            "Op-ed or blog post on politics/economics",
            "Research poster or presentation",
            "Class project report (methods/results)",
            "None of the above",
        ],
        data_export_tag="writing_experience",
        selector="MAVR",
    )
    tpl.add_te_question(
        blk_B,
        "Briefly describe a research project or paper you’ve worked on (if any). For example: a class paper, a memo, a data analysis assignment, a literature review, or a poster. In 2–4 sentences, mention the topic, your role, and any methods/data used.",
        data_export_tag="research_example",
    )

    # C. Research Tools
    tpl.add_mc_question(
        blk_C,
        "How comfortable are you using research databases (e.g., Google Scholar, JSTOR, EconLit)?",
        [
            "1 – Not comfortable",
            "2",
            "3",
            "4",
            "5 – Very comfortable",
        ],
        data_export_tag="db_comfort",
    )
    # Academic databases
    tpl.add_te_question(blk_C, "Other databases/tools:", data_export_tag="db_use_other")
    tpl.add_mc_question(
        blk_C,
        "Have you used any of the following academic databases to search for references? (select all that apply)",
        [
            "Google Scholar",
            "JSTOR",
            "EconLit",
            "Web of Science",
            "Scopus",
            "SSRN",
            "ProQuest",
            "HeinOnline",
            "WorldCat",
            "Project MUSE",
            "LexisNexis / Nexis Uni",
            "Other (see previous question)",
            "None",
        ],
        data_export_tag="db_use",
        selector="MAVR",
    )

    # D. Coding & Data Skills
    tpl.add_mc_question(
        blk_D,
        "How interested are you in learning or using coding for research?",
        [
            "1 – Not interested",
            "2",
            "3",
            "4",
            "5 – Very interested",
        ],
        data_export_tag="coding_interest",
    )
    tpl.add_mc_question(
        blk_D,
        "Which programming/data tools have you worked with? (select all that apply)",
        [
            "R",
            "Stata",
            "Python",
            "MATLAB",
            "SPSS",
            "Excel",
            "Julia",
            "None",
        ],
        data_export_tag="coding_tools",
        selector="MAVR",
    )
    # Removed git_comfort per request
    tpl.add_te_question(
        blk_D,
        "Describe a project where you used data analysis or coding (if any).",
        data_export_tag="coding_example",
    )

    # E. Task Preferences
    # Preamble describing typical lab activities
    tpl.add_db_question(
        blk_E,
        "In our lab, RAs help with literature reviews, coding and data cleaning, drafting protocols and IRB materials, organizing references (e.g., Zotero), preparing recruiting copy, and maintaining web/social presence. The list below helps us match you to tasks you’ll enjoy and learn from.",
        data_export_tag="task_preamble",
    )

    tpl.add_mc_question(
        blk_E,
        "Which task types interest you most? (select all that apply)",
        [
            "Targeted literature search (scoping/annotation)",
            "Writing drafts/summaries (analytical/academic)",
            "Data collection (scraping/surveys)",
            "Data cleaning & preparation",
            "Statistical analysis / visualization",
            "Experimental design / pilot implementation",
            "Protocol/SOP drafting & documentation",
            "IRB drafting / edits (with guidance)",
            "Reference management (Zotero organization)",
            "Participant recruiting copy/assets",
            "Website support / updates",
            "Social media / comms (Twitter/X, Instagram, LinkedIn, Bluesky)",
            "Administrative / logistics",
            "Other (write in below)",
        ],
        data_export_tag="task_types",
        selector="MAVR",
    )
    tpl.add_te_question(blk_E, "If you selected ‘Other’, please specify:", data_export_tag="task_other")
    tpl.add_mc_question(
        blk_E,
        "Roughly how many hours per week could you contribute this term?",
        ["1–3 hours", "4–6 hours", "7–10 hours", "10+ hours", "Unsure"],
        data_export_tag="weekly_hours",
    )
    tpl.add_te_question(
        blk_E,
        "Anything else we should know about your skills or interests?",
        data_export_tag="other_notes",
    )

    # F. Communication & Outreach (shortened)
    tpl.add_mc_question(
        blk_F,
        "How interested are you in communication & outreach tasks?",
        [
            "1 – Not interested",
            "2",
            "3",
            "4",
            "5 – Very interested",
        ],
        data_export_tag="comm_interest",
    )
    # Expand communication & outreach interest areas
    tpl.add_mc_question(
        blk_F,
        "Which communication/outreach activities are you interested in? (select all that apply)",
        [
            "Drafting research digests / plain-language summaries",
            "Editing and proofreading articles",
            "Newsletter drafting and curation",
            "Maintaining website pages / posting updates",
            "Designing assets (flyers/social cards)",
            "Participant recruitment (copy, channels)",
            "Setting up/managing LinkedIn and Bluesky accounts",
            "Managing existing social accounts (Twitter/X, Instagram)",
            "Organizing Zotero library / reference hygiene",
            "Supporting protocols/SOPs documentation",
            "Coordinating focused article reviews",
            "Other (write in below)",
        ],
        data_export_tag="comm_outreach_tasks",
        selector="MAVR",
    )
    tpl.add_te_question(
        blk_F,
        "If you selected ‘Other’, please add suggestions or areas you’d like to try:",
        data_export_tag="comm_outreach_other",
    )

    # Save
    out_file = outputs_dir() / "bpe_lab_ra_onboarding.qsf"
    tpl.save(str(out_file), pretty=False)
    print("Wrote:", out_file)


if __name__ == "__main__":
    build()
