"""
UC Lab Screener — Google Forms API (Python)
Creates a multi-section screener for Political Economy / Experimental Economics lab.

Auth options (choose one):
1) OAuth (Desktop flow; opens browser) — default
2) Service Account (no browser) — set env var GOOGLE_SERVICE_ACCOUNT_FILE

Scopes you may want later (read responses, edit form):
- https://www.googleapis.com/auth/forms.body
- https://www.googleapis.com/auth/forms.body.readonly
- https://www.googleapis.com/auth/forms.responses.readonly   (optional, for later analysis)
"""

import os
from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2 import service_account
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

# -----------------------
# Auth & service
# -----------------------
SCOPES = [
    "https://www.googleapis.com/auth/forms.body",
    "https://www.googleapis.com/auth/forms.body.readonly",
    "https://www.googleapis.com/auth/drive",
    # Add this later when you want to read responses:
    # "https://www.googleapis.com/auth/forms.responses.readonly",
]


def build_services():
    """Return (forms_service, drive_service, mode) based on env/config.

    - If GOOGLE_SERVICE_ACCOUNT_FILE is set, uses Service Account.
    - Else falls back to OAuth Desktop flow (client_secret.json).
    - Drive service is provided only if GOOGLE_DRIVE_FOLDER_ID is set.
    """
    sa_file = os.getenv("GOOGLE_SERVICE_ACCOUNT_FILE")
    drive_folder = os.getenv("GOOGLE_DRIVE_FOLDER_ID")
    share_email = os.getenv("GOOGLE_SHARE_EMAIL")

    if sa_file:
        creds = service_account.Credentials.from_service_account_file(sa_file, scopes=SCOPES)
        # Optional: domain-wide delegation impersonation
        subject = os.getenv("GOOGLE_IMPERSONATE_SUBJECT")
        if subject:
            creds = creds.with_subject(subject)
        forms_service = build("forms", "v1", credentials=creds)
        drive_service = build("drive", "v3", credentials=creds) if (drive_folder or share_email) else None
        return forms_service, drive_service, "service_account"

    # OAuth with token caching (token.json next to this file)
    here = Path(__file__).parent
    token_path = here / "token.json"
    client_secret_path = os.getenv(
        "GOOGLE_CLIENT_SECRET_FILE",
        str(here / "client_secret.json"),
    )
    creds = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(client_secret_path, SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for next run
        token_path.write_text(creds.to_json())
    forms_service = build("forms", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds) if (drive_folder or share_email) else None
    return forms_service, drive_service, "oauth"


service, drive_service, auth_mode = build_services()

# -----------------------
# 1) Create the empty form shell
# -----------------------
FORM_TITLE = "UC Experimental/Political Economy Lab — New Student Screener"
FORM_DESCRIPTION = (
    "Tell us about your skills, interests, and availability so we can match you "
    "to tasks in the lab (research assistance, experimental support, communication & outreach)."
)

# When creating a form, only info.title is allowed. Description must be set via batchUpdate.
form = {"info": {"title": FORM_TITLE}}
created = service.forms().create(body=form).execute()
form_id = created["formId"]
print("Created form:", form_id)

# Optionally move the form into a specific Drive folder if provided
DRIVE_FOLDER_ID = os.getenv("GOOGLE_DRIVE_FOLDER_ID")
if DRIVE_FOLDER_ID and drive_service is not None:
    try:
        meta = drive_service.files().get(fileId=form_id, fields="parents").execute()
        previous_parents = ",".join(meta.get("parents", []))
        drive_service.files().update(
            fileId=form_id,
            addParents=DRIVE_FOLDER_ID,
            removeParents=previous_parents,
            fields="id, parents",
        ).execute()
        print("Moved form into Drive folder:", DRIVE_FOLDER_ID)
    except Exception as e:
        print("Warning: could not move form into Drive folder:", e)

# Optionally share the form with a specific user email
SHARE_EMAIL = os.getenv("GOOGLE_SHARE_EMAIL")
if SHARE_EMAIL and drive_service is not None:
    try:
        perm_body = {"type": "user", "role": "writer", "emailAddress": SHARE_EMAIL}
        drive_service.permissions().create(
            fileId=form_id,
            body=perm_body,
            sendNotificationEmail=False,
            fields="id"
        ).execute()
        print("Shared form with:", SHARE_EMAIL)
    except Exception as e:
        print("Warning: could not share form:", e)

# Utility to build page breaks (sections)
def section(title, description=""):
    return {
        "createItem": {
            "item": {
                "title": title,
                "description": description,
                "pageBreakItem": {}
            },
            "location": {"index": 0}  # We'll fix indices as we build below
        }
    }

# Utility to append requests with auto-incremented indices
def with_indices(requests):
    """Assigns sequential indices so items are appended in order."""
    for i, req in enumerate(requests):
        # Every createItem must have a location.index; insert at the end by increasing index
        if "createItem" in req and "location" in req["createItem"]:
            req["createItem"]["location"]["index"] = i
    return requests

# -----------------------
# 2) Build the full survey
#    We add a page break (section) header, then its questions, then next section, etc.
# -----------------------
requests = []

# First request: set description via updateFormInfo
requests.append({
    "updateFormInfo": {
        "info": {"description": FORM_DESCRIPTION},
        "updateMask": "description"
    }
})

# ===== Section A: Background & Motivation =====
requests.append(section(
    "A. Background & Motivation",
    "A few basics to help us organize tasks and communicate with you."
))
requests += [
    {
        "createItem": {
            "item": {
                "title": "Full Name",
                "questionItem": {"question": {"required": True, "textQuestion": {}}}
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Email",
                "questionItem": {"question": {"required": True, "textQuestion": {}}}
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Year/Role",
                "questionItem": {
                    "question": {
                        "required": True,
                        "choiceQuestion": {
                            "type": "RADIO",
                            "options": [
                                {"value": "Freshman/1st year (UG)"},
                                {"value": "Sophomore (UG)"},
                                {"value": "Junior (UG)"},
                                {"value": "Senior (UG)"},
                                {"value": "Master’s"},
                                {"value": "PhD"},
                                {"value": "Other"}
                            ],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "What motivated you to participate in the Political Economy & Experimental Economics Lab?",
                "questionItem": {"question": {"required": False, "textQuestion": {"paragraph": True}}}
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Which areas interest you most? (select all that apply)",
                "questionItem": {
                    "question": {
                        "required": False,
                        "choiceQuestion": {
                            "type": "CHECKBOX",
                            "options": [
                                {"value": "Behavioral economics"},
                                {"value": "Political institutions"},
                                {"value": "Development economics"},
                                {"value": "Experimental design"},
                                {"value": "Other (write in below)"}
                            ],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "If you selected “Other”, please specify:",
                "questionItem": {"question": {"required": False, "textQuestion": {"paragraph": False}}}
            },
            "location": {"index": 0}
        }
    },
]

# ===== Section B: Research & Writing Skills =====
requests.append(section(
    "B. Research & Writing Skills",
    "Self-assess your writing and research experience."
))
requests += [
    {
        "createItem": {
            "item": {
                "title": "How confident are you in your academic writing skills?",
                "questionItem": {
                    "question": {
                        "required": True,
                        "scaleQuestion": {
                            "low": 1, "high": 5,
                            "lowLabel": "Not confident", "highLabel": "Very confident"
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Have you written any of the following? (select all that apply)",
                "questionItem": {
                    "question": {
                        "required": False,
                        "choiceQuestion": {
                            "type": "CHECKBOX",
                            "options": [
                                {"value": "Literature review"},
                                {"value": "Research paper with bibliography"},
                                {"value": "Policy memo"},
                                {"value": "None of the above"}
                            ],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Briefly describe a research project or paper you’ve worked on (if any).",
                "questionItem": {"question": {"required": False, "textQuestion": {"paragraph": True}}}
            },
            "location": {"index": 0}
        }
    },
]

# ===== Section C: Research Tools =====
requests.append(section(
    "C. Research Tools",
    "Your familiarity with research discovery platforms."
))
requests += [
    {
        "createItem": {
            "item": {
                "title": "How comfortable are you using research databases (e.g., Google Scholar, JSTOR, EconLit)?",
                "questionItem": {
                    "question": {
                        "required": True,
                        "scaleQuestion": {
                            "low": 1, "high": 5,
                            "lowLabel": "Not comfortable", "highLabel": "Very comfortable"
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Which databases/tools have you used? (select all that apply)",
                "questionItem": {
                    "question": {
                        "required": False,
                        "choiceQuestion": {
                            "type": "CHECKBOX",
                            "options": [
                                {"value": "Google Scholar"},
                                {"value": "JSTOR"},
                                {"value": "EconLit"},
                                {"value": "Web of Science"},
                                {"value": "SSRN"},
                                {"value": "Other (write in below)"}
                            ],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Other databases/tools:",
                "questionItem": {"question": {"required": False, "textQuestion": {"paragraph": False}}}
            },
            "location": {"index": 0}
        }
    },
]

# ===== Section D: Coding & Data Skills =====
requests.append(section(
    "D. Coding & Data Skills",
    "Your interest and experience with coding, data, and reproducible workflows."
))
requests += [
    {
        "createItem": {
            "item": {
                "title": "How interested are you in learning or using coding for research?",
                "questionItem": {
                    "question": {
                        "required": True,
                        "scaleQuestion": {
                            "low": 1, "high": 5,
                            "lowLabel": "Not interested", "highLabel": "Very interested"
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Which programming/data tools have you worked with? (select all that apply)",
                "questionItem": {
                    "question": {
                        "required": False,
                        "choiceQuestion": {
                            "type": "CHECKBOX",
                            "options": [
                                {"value": "R"},
                                {"value": "Stata"},
                                {"value": "Python"},
                                {"value": "MATLAB"},
                                {"value": "SPSS"},
                                {"value": "Excel"},
                                {"value": "Julia"},
                                {"value": "None"}
                            ],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "How comfortable are you with version control (e.g., Git/GitHub)?",
                "questionItem": {
                    "question": {
                        "required": False,
                        "scaleQuestion": {
                            "low": 1, "high": 5,
                            "lowLabel": "Not comfortable", "highLabel": "Very comfortable"
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Describe a project where you used data analysis or coding (if any).",
                "questionItem": {"question": {"required": False, "textQuestion": {"paragraph": True}}}
            },
            "location": {"index": 0}
        }
    },
]

# ===== Section E: Task Preferences =====
requests.append(section(
    "E. Task Preferences",
    "What kinds of tasks would you like to take on?"
))
requests += [
    {
        "createItem": {
            "item": {
                "title": "Which task types interest you most? (select all that apply)",
                "questionItem": {
                    "question": {
                        "required": False,
                        "choiceQuestion": {
                            "type": "CHECKBOX",
                            "options": [
                                {"value": "Literature review & writing"},
                                {"value": "Data collection / cleaning"},
                                {"value": "Coding & analysis"},
                                {"value": "Experimental design / pilot tasks"},
                                {"value": "Administrative / logistics"},
                                {"value": "Other (write in below)"}
                            ],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "If you selected “Other”, please specify:",
                "questionItem": {"question": {"required": False, "textQuestion": {}}}
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Roughly how many hours per week could you contribute this term?",
                "questionItem": {
                    "question": {
                        "required": False,
                        "choiceQuestion": {
                            "type": "RADIO",
                            "options": [
                                {"value": "1–3 hours"},
                                {"value": "4–6 hours"},
                                {"value": "7–10 hours"},
                                {"value": "10+ hours"},
                                {"value": "Unsure"}
                            ],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Anything else we should know about your skills or interests?",
                "questionItem": {"question": {"required": False, "textQuestion": {"paragraph": True}}}
            },
            "location": {"index": 0}
        }
    },
]

# ===== Section F: Communication & Outreach (Visibility, Documentation, Recruiting) =====
requests.append(section(
    "F. Communication & Outreach (Visibility, Documentation, Recruiting)",
    "Help us share results, recruit participants, document protocols, and keep the lab visible."
))
requests += [
    {
        "createItem": {
            "item": {
                "title": "How interested are you in communication & outreach tasks?",
                "questionItem": {
                    "question": {
                        "required": True,
                        "scaleQuestion": {
                            "low": 1, "high": 5,
                            "lowLabel": "Not interested", "highLabel": "Very interested"
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "How confident are you in communicating research to non-specialists (plain-language summaries, explainers)?",
                "questionItem": {
                    "question": {
                        "required": True,
                        "scaleQuestion": {
                            "low": 1, "high": 5,
                            "lowLabel": "Not confident", "highLabel": "Very confident"
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "How comfortable are you documenting processes (writing SOPs/protocols/checklists)?",
                "questionItem": {
                    "question": {
                        "required": True,
                        "scaleQuestion": {
                            "low": 1, "high": 5,
                            "lowLabel": "Not comfortable", "highLabel": "Very comfortable"
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },

    # Channels
    {
        "createItem": {
            "item": {
                "title": "Which communication channels are you interested in contributing to? (select all that apply)",
                "description": "Website, newsletter, social, recruiting copy, documentation, etc.",
                "questionItem": {
                    "question": {
                        "required": False,
                        "choiceQuestion": {
                            "type": "CHECKBOX",
                            "options": [
                                {"value": "Lab website (news posts/updates)"},
                                {"value": "Newsletter (digests, spotlights)"},
                                {"value": "Social media (e.g., X/Twitter, Instagram, LinkedIn)"},
                                {"value": "Research briefs / plain-language summaries"},
                                {"value": "Participant recruiting copy (flyers, emails)"},
                                {"value": "Event announcements"},
                                {"value": "Internal documentation (protocols, SOPs, templates)"},
                                {"value": "Other (write in below)"}
                            ],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "If you selected “Other” channels, tell us which:",
                "questionItem": {"question": {"required": False, "textQuestion": {"paragraph": True}}}
            },
            "location": {"index": 0}
        }
    },

    # Tools/skills
    {
        "createItem": {
            "item": {
                "title": "Which tools or skills have you used for communication/outreach? (select all that apply)",
                "questionItem": {
                    "question": {
                        "required": False,
                        "choiceQuestion": {
                            "type": "CHECKBOX",
                            "options": [
                                {"value": "Canva (design tool)"},
                                {"value": "Basic HTML/Markdown for web posts"},
                                {"value": "CMS editing (e.g., WordPress, Drupal, campus CMS)"},
                                {"value": "Email newsletter platforms (e.g., Mailchimp, Substack)"},
                                {"value": "Social scheduling (e.g., Buffer, Hootsuite)"},
                                {"value": "Copyediting/proofreading"},
                                {"value": "Image/figure editing (e.g., PowerPoint, Illustrator)"},
                                {"value": "None of the above"}
                            ],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },

    # Preferences & cadence
    {
        "createItem": {
            "item": {
                "title": "What Communication & Outreach tasks interest you most? (select all that apply)",
                "questionItem": {
                    "question": {
                        "required": False,
                        "choiceQuestion": {
                            "type": "CHECKBOX",
                            "options": [
                                {"value": "Writing research digests/plain-language summaries"},
                                {"value": "Drafting newsletter items (news, opportunities, highlights)"},
                                {"value": "Website updates (posting, formatting, light edits)"},
                                {"value": "Creating templates (newsletter, protocols, update checklists)"},
                                {"value": "Designing flyers or social cards (e.g., Canva)"},
                                {"value": "Participant recruiting & outreach copy"},
                                {"value": "Documenting lab protocols/SOPs"},
                                {"value": "Other (write in below)"}
                            ],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "If you selected “Other”, what task(s) did you have in mind?",
                "questionItem": {"question": {"required": False, "textQuestion": {"paragraph": True}}}
            },
            "location": {"index": 0}
        }
    },

    # Experience example
    {
        "createItem": {
            "item": {
                "title": "Share a brief example of communication work you’ve done (class, club, internship, personal).",
                "description": "Optional: link or describe the piece and your role.",
                "questionItem": {"question": {"required": False, "textQuestion": {"paragraph": True}}}
            },
            "location": {"index": 0}
        }
    },

    # Commitment & consent
    {
        "createItem": {
            "item": {
                "title": "How comfortable are you committing to a recurring communication task (e.g., monthly newsletter slot)?",
                "questionItem": {
                    "question": {
                        "required": False,
                        "scaleQuestion": {
                            "low": 1, "high": 5,
                            "lowLabel": "Prefer ad hoc only",
                            "highLabel": "Comfortable with recurring"
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Preferred cadence for communication tasks:",
                "questionItem": {
                    "question": {
                        "required": False,
                        "choiceQuestion": {
                            "type": "RADIO",
                            "options": [
                                {"value": "Weekly"},
                                {"value": "Biweekly"},
                                {"value": "Monthly"},
                                {"value": "Ad hoc / project-based"},
                                {"value": "No preference"}
                            ],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "If your work is featured publicly (website/newsletter/social), how should we attribute you?",
                "description": "e.g., full name, first name + initial, anonymous, or a preferred credit line.",
                "questionItem": {"question": {"required": False, "textQuestion": {}}}
            },
            "location": {"index": 0}
        }
    },
    {
        "createItem": {
            "item": {
                "title": "Do you consent to the lab using your contributed outreach content (edited for clarity/length) on public channels?",
                "questionItem": {
                    "question": {
                        "required": True,
                        "choiceQuestion": {
                            "type": "RADIO",
                            "options": [{"value": "Yes"}, {"value": "No"}, {"value": "Ask me each time"}],
                            "shuffle": False
                        }
                    }
                }
            },
            "location": {"index": 0}
        }
    },
]

# Assign increasing indices so the form preserves the order above
requests = with_indices(requests)

# -----------------------
# 3) Push everything to the form
# -----------------------
service.forms().batchUpdate(formId=form_id, body={"requests": requests}).execute()

print("Form built! Open it in your browser from Google Forms > (Your Drive) > UC Experimental/Political Economy Lab — New Student Screener")
