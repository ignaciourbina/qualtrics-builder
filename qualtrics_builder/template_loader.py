import json
import copy
import re
from typing import Dict, List, Optional


class QSFTemplate:
    """
    Wraps a Qualtrics-exported QSF JSON document, allowing adding questions
    into existing blocks while preserving structure and metadata. Ensures
    STAT remains last and QC reflects question count.
    """

    def __init__(self, data: Dict):
        self.data = data
        self.elements = self.data.get("SurveyElements", [])

    @classmethod
    def from_file(cls, path: str) -> "QSFTemplate":
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return cls(data)

    def to_dict(self) -> Dict:
        return copy.deepcopy(self.data)

    def _find_element(self, element_type: str) -> Optional[Dict]:
        for el in self.elements:
            if el.get("Element") == element_type:
                return el
        return None

    def list_blocks(self) -> List[Dict]:
        bl = self._find_element("BL")
        return bl.get("Payload", []) if bl else []

    def get_block_by_id(self, block_id: str) -> Optional[Dict]:
        for b in self.list_blocks():
            if b.get("ID") == block_id:
                return b
        return None

    def get_default_block(self) -> Optional[Dict]:
        for b in self.list_blocks():
            if b.get("Type") == "Default":
                return b
        return None

    def _next_qid(self) -> str:
        max_num = 0
        for el in self.elements:
            if el.get("Element") == "SQ":
                pa = el.get("PrimaryAttribute", "")
                m = re.fullmatch(r"QID(\d+)", pa)
                if m:
                    max_num = max(max_num, int(m.group(1)))
        return f"QID{max_num + 1}"

    def _ensure_qc_count(self) -> None:
        qc = self._find_element("QC")
        if not qc:
            return
        sq_count = sum(1 for e in self.elements if e.get("Element") == "SQ")
        # Use integer like exports often do
        qc["SecondaryAttribute"] = sq_count

    def _insert_sq_before_stat(self, sq_element: Dict) -> None:
        # insert before STAT (last)
        for i, el in enumerate(self.elements):
            if el.get("Element") == "STAT":
                self.elements.insert(i, sq_element)
                return
        # Fallback: append
        self.elements.append(sq_element)

    def _append_block_element(self, block_id: str, qid: str) -> None:
        blk = self.get_block_by_id(block_id)
        if not blk:
            raise ValueError(f"Block {block_id} not found")
        blk.setdefault("BlockElements", []).append({"Type": "Question", "QuestionID": qid})

    def add_mc_question(
        self,
        block_id: Optional[str],
        question_text: str,
        choices: List[str],
        data_export_tag: Optional[str] = None,
        selector: str = "SAVR",
        sub_selector: str = "TX",
    ) -> str:
        qid = self._next_qid()
        tag = data_export_tag or f"Q{qid[3:]}"
        choices_dict = {str(i + 1): {"Display": c} for i, c in enumerate(choices)}
        payload = {
            "QuestionText": question_text,
            "DataExportTag": tag,
            "QuestionType": "MC",
            "Selector": selector,
            "SubSelector": sub_selector,
            "DataVisibility": {"Private": False, "Hidden": False},
            "Configuration": {"QuestionDescriptionOption": "UseText"},
            "QuestionDescription": question_text,
            "QuestionText_Unsafe": question_text,
            "Choices": choices_dict,
            # Exports typically use string identifiers for orders
            "ChoiceOrder": [str(i + 1) for i in range(len(choices))],
            "Validation": {"Settings": {"ForceResponse": "OFF", "Type": "None"}},
            "Language": [],
            "NextChoiceId": len(choices) + 1,
            "NextAnswerId": 1,
            "QuestionID": qid,
            # Include Randomization key to mirror exports with safe defaults
            "Randomization": {
                "Type": "Advanced",
                "Advanced": {
                    "FixedOrder": [str(i + 1) for i in range(len(choices))],
                    "RandomSubSet": [],
                    "RandomizeAll": [],
                    "ScaleReversal": [],
                    "TotalRandSubset": 0,
                    "Undisplayed": [],
                },
                "ConsistentScaleReversal": False,
                "EvenPresentation": False,
                "TotalRandSubset": "",
            },
        }
        sq = {
            "SurveyID": self.data["SurveyEntry"]["SurveyID"],
            "Element": "SQ",
            "PrimaryAttribute": qid,
            "SecondaryAttribute": question_text,
            "TertiaryAttribute": None,
            "Payload": payload,
        }
        self._insert_sq_before_stat(sq)
        # Append to block
        target_block_id = block_id or (self.get_default_block() or {}).get("ID")
        if not target_block_id:
            raise ValueError("No block_id provided and no Default block present")
        self._append_block_element(target_block_id, qid)
        self._ensure_qc_count()
        return qid

    def add_te_question(
        self, block_id: Optional[str], question_text: str, data_export_tag: Optional[str] = None, selector: str = "SL"
    ) -> str:
        qid = self._next_qid()
        tag = data_export_tag or f"Q{qid[3:]}"
        payload = {
            "QuestionText": question_text,
            "DefaultChoices": False,
            "DataExportTag": tag,
            "QuestionType": "TE",
            "Selector": selector,
            "DataVisibility": {"Private": False, "Hidden": False},
            "Configuration": {"QuestionDescriptionOption": "UseText"},
            "QuestionDescription": question_text,
            "QuestionText_Unsafe": question_text,
            "Validation": {"Settings": {"Type": "None"}},
            "GradingData": [],
            "Language": [],
            "NextChoiceId": 4,
            "NextAnswerId": 1,
            "SearchSource": {"AllowFreeResponse": "false"},
            "QuestionID": qid,
        }
        sq = {
            "SurveyID": self.data["SurveyEntry"]["SurveyID"],
            "Element": "SQ",
            "PrimaryAttribute": qid,
            "SecondaryAttribute": question_text,
            "TertiaryAttribute": None,
            "Payload": payload,
        }
        self._insert_sq_before_stat(sq)
        target_block_id = block_id or (self.get_default_block() or {}).get("ID")
        if not target_block_id:
            raise ValueError("No block_id provided and no Default block present")
        self._append_block_element(target_block_id, qid)
        self._ensure_qc_count()
        return qid

    def add_db_question(self, block_id: Optional[str], text_content: str, data_export_tag: Optional[str] = None) -> str:
        """Add a Descriptive Text (Display) question, matching export schema."""
        qid = self._next_qid()
        tag = data_export_tag or f"Q{qid[3:]}"
        payload = {
            "QuestionText": text_content,
            "DefaultChoices": False,
            "DataExportTag": tag,
            "QuestionType": "DB",
            "Selector": "TB",
            "DataVisibility": {"Private": False, "Hidden": False},
            "Configuration": {"QuestionDescriptionOption": "UseText"},
            "QuestionDescription": text_content,
            "QuestionText_Unsafe": text_content,
            "ChoiceOrder": [],
            "Validation": {"Settings": {"Type": "None"}},
            "GradingData": [],
            "Language": [],
            "NextChoiceId": 4,
            "NextAnswerId": 1,
            "QuestionID": qid,
        }
        sq = {
            "SurveyID": self.data["SurveyEntry"]["SurveyID"],
            "Element": "SQ",
            "PrimaryAttribute": qid,
            "SecondaryAttribute": text_content,
            "TertiaryAttribute": None,
            "Payload": payload,
        }
        self._insert_sq_before_stat(sq)
        target_block_id = block_id or (self.get_default_block() or {}).get("ID")
        if not target_block_id:
            raise ValueError("No block_id provided and no Default block present")
        self._append_block_element(target_block_id, qid)
        self._ensure_qc_count()
        return qid

    def save(self, path: str, pretty: bool = False) -> None:
        if pretty:
            txt = json.dumps(self.data, indent=2)
        else:
            txt = json.dumps(self.data, separators=(",", ":"))
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)
