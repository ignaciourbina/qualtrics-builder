import json
import copy


class QSFGenerator:
    """
    A class to programmatically generate Qualtrics QSF file structures.
    It focuses on keeping metadata intact and iteratively adding questions
    to a default survey block. Ensures STAT element is last.
    """

    def __init__(
        self,
        survey_name="Survey-Template-v2",
        survey_owner_id="UR_7aDaEZt4xncCqc6",
        survey_brand_id="stonybrookuniversity",
        creator_id="UR_7aDaEZt4xncCqc6",
        creation_date_str="2025-06-04 15:45:45",
        last_modified_str="2025-06-04 15:47:39",
    ):
        """
        Initializes the QSFGenerator with base QSF structure and specific metadata.
        SurveyID is fixed to "SV_6g1bkEcLPtkqrt4".
        Timestamps and other IDs are taken from the example QSF for exact reproduction.
        The STAT element is defined here but added to SurveyElements only upon export.
        """
        self.survey_id = "SV_6g1bkEcLPtkqrt4"  # SurveyID is now hardcoded
        self.survey_name = survey_name
        self.question_id_counter = 0
        self.added_questions_details = {}  # Stores QID -> question_payload for inspection

        # Define the STAT element separately to ensure it's added last.
        self.stat_element = {
            "SurveyID": self.survey_id,
            "Element": "STAT",
            "PrimaryAttribute": "Survey Statistics",
            "SecondaryAttribute": None,
            "TertiaryAttribute": None,
            "Payload": {"MobileCompatible": True, "ID": "Survey Statistics"},
        }

        # Base QSF structure, derived from the provided example (STAT omitted here).
        self.qsf_data = {
            "SurveyEntry": {
                "SurveyID": self.survey_id,
                "SurveyName": self.survey_name,
                "SurveyDescription": None,
                "SurveyOwnerID": survey_owner_id,
                "SurveyBrandID": survey_brand_id,
                "DivisionID": None,
                "SurveyLanguage": "EN",
                "SurveyActiveResponseSet": "RS_egMjYarj3XbMIUS",
                "SurveyStatus": "Inactive",
                "SurveyStartDate": "0000-00-00 00:00:00",
                "SurveyExpirationDate": "0000-00-00 00:00:00",
                "SurveyCreationDate": creation_date_str,
                "CreatorID": creator_id,
                "LastModified": last_modified_str,
                "LastAccessed": "0000-00-00 00:00:00",
                "LastActivated": "0000-00-00 00:00:00",
                "Deleted": None,
            },
            "SurveyElements": [
                {
                    "SurveyID": self.survey_id,
                    "Element": "BL",
                    "PrimaryAttribute": "Survey Blocks",
                    "SecondaryAttribute": None,
                    "TertiaryAttribute": None,
                    "Payload": [
                        {
                            "Type": "Default",
                            "Description": "Block-1",
                            "ID": "BL_8cvoCOLsAjxx03A",
                            "BlockElements": [],
                        },
                        {
                            "Type": "Trash",
                            "Description": "Trash / Unused Questions",
                            "ID": "BL_eG4x0mW97sOE4Zg",
                        },
                    ],
                },
                {
                    "SurveyID": self.survey_id,
                    "Element": "FL",
                    "PrimaryAttribute": "Survey Flow",
                    "SecondaryAttribute": None,
                    "TertiaryAttribute": None,
                    "Payload": {
                        "Flow": [
                            {"ID": "BL_8cvoCOLsAjxx03A", "Type": "Block", "FlowID": "FL_2"},
                            {"ID": "BL_3yM24qEXy4nLsQ6", "Type": "Standard", "FlowID": "FL_3"},
                        ],
                        "Properties": {"Count": 3},
                        "FlowID": "FL_1",
                        "Type": "Root",
                    },
                },
                {
                    "SurveyID": self.survey_id,
                    "Element": "PL",
                    "PrimaryAttribute": "Preview Link",
                    "SecondaryAttribute": None,
                    "TertiaryAttribute": None,
                    "Payload": {
                        "PreviewType": "Brand",
                        "PreviewID": "7a505158-c18a-4260-bc73-b009fb39689c",
                    },
                },
                {
                    "SurveyID": self.survey_id,
                    "Element": "PROJ",
                    "PrimaryAttribute": "CORE",
                    "SecondaryAttribute": None,
                    "TertiaryAttribute": "1.1.0",
                    "Payload": {"ProjectCategory": "CORE", "SchemaVersion": "1.1.0"},
                },
                {
                    "SurveyID": self.survey_id,
                    "Element": "QC",
                    "PrimaryAttribute": "Survey Question Count",
                    "SecondaryAttribute": "0",
                    "TertiaryAttribute": None,
                    "Payload": None,
                },
                {
                    "SurveyID": self.survey_id,
                    "Element": "RS",
                    "PrimaryAttribute": "RS_egMjYarj3XbMIUS",
                    "SecondaryAttribute": "Default Response Set",
                    "TertiaryAttribute": None,
                    "Payload": None,
                },
                {
                    "SurveyID": self.survey_id,
                    "Element": "SCO",
                    "PrimaryAttribute": "Scoring",
                    "SecondaryAttribute": None,
                    "TertiaryAttribute": None,
                    "Payload": {
                        "ScoringCategories": [],
                        "ScoringCategoryGroups": [],
                        "ScoringSummaryCategory": None,
                        "ScoringSummaryAfterQuestions": 0,
                        "ScoringSummaryAfterSurvey": 0,
                        "DefaultScoringCategory": None,
                        "AutoScoringCategory": None,
                    },
                },
                {
                    "SurveyID": self.survey_id,
                    "Element": "SO",
                    "PrimaryAttribute": "Survey Options",
                    "SecondaryAttribute": None,
                    "TertiaryAttribute": None,
                    "Payload": {
                        "BackButton": "false",
                        "SaveAndContinue": "true",
                        "SurveyProtection": "PublicSurvey",
                        "BallotBoxStuffingPrevention": "false",
                        "NoIndex": "Yes",
                        "SecureResponseFiles": "true",
                        "SurveyExpiration": "None",
                        "SurveyTermination": "DefaultMessage",
                        "Header": "",
                        "Footer": "",
                        "ProgressBarDisplay": "None",
                        "PartialData": "+1 week",
                        "ValidationMessage": "",
                        "PreviousButton": "",
                        "NextButton": "",
                        "SurveyTitle": "Qualtrics Survey | Qualtrics Experience Management",
                        "SkinLibrary": survey_brand_id,
                        "SkinType": "templated",
                        "Skin": {
                            "brandingId": "8472729449",
                            "templateId": "*base",
                            "overrides": None,
                        },
                        "NewScoring": 1,
                        "SurveyMetaDescription": "The most powerful, simple and trusted way to gather experience data. Start your journey to experience management and try a free account today.",
                        "SurveyName": self.survey_name,
                    },
                },
            ],
        }

        self.default_block_elements_list = None
        if (
            self.qsf_data["SurveyElements"][0]["Element"] == "BL"
            and self.qsf_data["SurveyElements"][0]["Payload"][0]["Type"] == "Default"
            and self.qsf_data["SurveyElements"][0]["Payload"][0]["ID"]
            == "BL_8cvoCOLsAjxx03A"
        ):
            self.default_block_elements_list = self.qsf_data["SurveyElements"][0][
                "Payload"
            ][0]["BlockElements"]
        else:
            for survey_element in self.qsf_data["SurveyElements"]:
                if survey_element.get("Element") == "BL":
                    for block_payload_item in survey_element.get("Payload", []):
                        if (
                            block_payload_item.get("Type") == "Default"
                            and block_payload_item.get("ID") == "BL_8cvoCOLsAjxx03A"
                        ):
                            self.default_block_elements_list = block_payload_item[
                                "BlockElements"
                            ]
                            break
                    if self.default_block_elements_list is not None:
                        break

        if self.default_block_elements_list is None:
            raise ValueError(
                "Could not find the default block (BL_8cvoCOLsAjxx03A) to add questions to."
            )

    def _get_next_ids(self):
        self.question_id_counter += 1
        qid = f"QID{self.question_id_counter}"
        data_export_tag = f"Q{self.question_id_counter}"
        return qid, data_export_tag

    def _add_question_to_block(self, qid):
        if self.default_block_elements_list is not None:
            self.default_block_elements_list.append({"Type": "Question", "QuestionID": qid})
        else:
            raise Exception(
                "Default block elements list not found. Cannot add question to block."
            )

    def _add_sq_element(self, qid, question_text_as_secondary_attr, payload):
        sq_element = {
            "SurveyID": self.survey_id,
            "Element": "SQ",
            "PrimaryAttribute": qid,
            "SecondaryAttribute": question_text_as_secondary_attr,
            "TertiaryAttribute": None,
            "Payload": payload,
        }
        # The SQ elements are added before the STAT element
        self.qsf_data["SurveyElements"].append(sq_element)
        self.added_questions_details[qid] = copy.deepcopy(payload)

    def add_mc_question(self, question_text, choices_list, selector="SAVR", sub_selector="TX"):
        qid, data_export_tag = self._get_next_ids()
        choices_dict = {
            str(i + 1): {"Display": choice_text}
            for i, choice_text in enumerate(choices_list)
        }
        choice_order_final = [i + 1 for i in range(len(choices_list))]
        payload = {
            "QuestionText": question_text,
            "DataExportTag": data_export_tag,
            "QuestionType": "MC",
            "Selector": selector,
            "SubSelector": sub_selector,
            "DataVisibility": {"Private": False, "Hidden": False},
            "Configuration": {
                "QuestionDescriptionOption": "UseText",
                "Autoscale": {
                    "YScale": {
                        "Name": "agreeDisagree",
                        "Type": "likert",
                        "Reverse": False,
                    }
                },
            },
            "QuestionDescription": question_text,
            "Choices": choices_dict,
            "ChoiceOrder": choice_order_final,
            "Validation": {"Settings": {"ForceResponse": "OFF", "Type": "None"}},
            "Language": [],
            "NextChoiceId": len(choices_list) + 1,
            "NextAnswerId": 1,
            "QuestionID": qid,
        }
        self._add_sq_element(qid, question_text, payload)
        self._add_question_to_block(qid)
        return qid

    def add_db_question(self, text_content):
        qid, data_export_tag = self._get_next_ids()
        payload = {
            "QuestionText": text_content,
            "DefaultChoices": False,
            "DataExportTag": data_export_tag,
            "QuestionType": "DB",
            "Selector": "TB",
            "DataVisibility": {"Private": False, "Hidden": False},
            "Configuration": {"QuestionDescriptionOption": "UseText"},
            "QuestionDescription": text_content,
            "ChoiceOrder": [],
            "Validation": {"Settings": {"Type": "None"}},
            "GradingData": [],
            "Language": [],
            "NextChoiceId": 4,
            "NextAnswerId": 1,
            "QuestionID": qid,
        }
        self._add_sq_element(qid, text_content, payload)
        self._add_question_to_block(qid)
        return qid

    def add_matrix_question(
        self,
        question_text,
        statements_list,
        scale_points_list,
        selector="Likert",
        sub_selector="SingleAnswer",
    ):
        qid, data_export_tag = self._get_next_ids()
        choices_dict = {
            str(i + 1): {"Display": stmt_text}
            for i, stmt_text in enumerate(statements_list)
        }
        choice_order_final = [str(i + 1) for i in range(len(statements_list))]
        answers_dict = {
            str(i + 1): {"Display": sp_text}
            for i, sp_text in enumerate(scale_points_list)
        }
        answer_order_final = [str(i + 1) for i in range(len(scale_points_list))]
        payload = {
            "QuestionText": question_text,
            "DefaultChoices": False,
            "DataExportTag": data_export_tag,
            "QuestionType": "Matrix",
            "Selector": selector,
            "SubSelector": sub_selector,
            "DataVisibility": {"Private": False, "Hidden": False},
            "Configuration": {
                "QuestionDescriptionOption": "UseText",
                "TextPosition": "inline",
                "ChoiceColumnWidth": 25,
                "RepeatHeaders": "none",
                "WhiteSpace": "OFF",
                "MobileFirst": True,
                "Autoscale": {
                    "XScale": {"Name": "hedonic", "Type": "likert", "Reverse": False}
                },
            },
            "QuestionDescription": question_text,
            "Choices": choices_dict,
            "ChoiceOrder": choice_order_final,
            "Answers": answers_dict,
            "AnswerOrder": answer_order_final,
            "Validation": {"Settings": {"ForceResponse": "OFF", "Type": "None"}},
            "GradingData": [],
            "Language": [],
            "NextChoiceId": len(statements_list) + 1,
            "NextAnswerId": len(scale_points_list) + 1,
            "ChoiceDataExportTags": False,
            "QuestionID": qid,
        }
        self._add_sq_element(qid, question_text, payload)
        self._add_question_to_block(qid)
        return qid

    def add_te_question(self, question_text, selector="SL"):
        qid, data_export_tag = self._get_next_ids()
        validation_settings = {
            "ForceResponse": "OFF",
            "ForceResponseType": "ON",
            "Type": "None",
            "MinChars": "1",
            "ContentType": None,
            "ValidDateType": "DateWithFormat",
            "ValidPhoneType": "ValidUSPhone",
            "ValidZipType": "ValidUSZip",
            "ValidNumber": {"Min": "", "Max": "", "NumDecimals": ""},
        }
        payload = {
            "QuestionText": question_text,
            "DefaultChoices": False,
            "DataExportTag": data_export_tag,
            "QuestionType": "TE",
            "Selector": selector,
            "DataVisibility": {"Private": False, "Hidden": False},
            "Configuration": {"QuestionDescriptionOption": "UseText"},
            "QuestionDescription": question_text,
            "Validation": {"Settings": validation_settings},
            "GradingData": [],
            "Language": [],
            "NextChoiceId": 4,
            "NextAnswerId": 1,
            "SearchSource": {"AllowFreeResponse": "false"},
            "QuestionID": qid,
        }
        self._add_sq_element(qid, question_text, payload)
        self._add_question_to_block(qid)
        return qid

    def get_qsf_json(self, indent=2):
        """
        Returns the generated QSF data as a JSON formatted string,
        ensuring the STAT element is appended last.
        """
        output_data = copy.deepcopy(self.qsf_data)
        output_data["SurveyElements"].append(self.stat_element)
        return json.dumps(output_data, indent=indent)

    def get_qsf_data(self):
        """
        Returns the QSF data as a Python dictionary,
        ensuring the STAT element is appended last.
        """
        output_data = copy.deepcopy(self.qsf_data)
        output_data["SurveyElements"].append(self.stat_element)
        return output_data

