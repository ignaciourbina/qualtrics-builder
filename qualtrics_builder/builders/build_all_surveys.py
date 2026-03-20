"""
Build multiple Qualtrics surveys using QSFGenerator.

Usage:
  python -m qualtrics_builder.builders.build_all_surveys
"""

from qualtrics_builder.qsf_generator import QSFGenerator
from pathlib import Path


def _outputs_dir() -> Path:
    # Resolve project root for qualtrics-builder and place outputs there
    root = Path(__file__).resolve().parents[2]
    root.mkdir(parents=True, exist_ok=True)
    return root


def build_political_attitudes() -> None:
    survey = QSFGenerator(
        survey_name="Political Attitudes Survey",
        survey_owner_id="UR_yourUserID",
        survey_brand_id="yourbrand",
        creator_id="UR_yourUserID",
    )

    survey.add_mc_question(
        "Generally speaking, do you usually think of yourself as a Democrat, "
        "a Republican, an independent, or what?",
        ["Democrat", "Republican", "Independent", "Other party (please specify)"],
    )

    survey.add_mc_question(
        "Would you call yourself a strong Democrat/Republican or a not very "
        "strong Democrat/Republican?",
        ["Strong", "Not very strong"],
    )

    survey.add_mc_question(
        "Do you think of yourself as closer to the Republican Party or to the "
        "Democratic Party?",
        ["Closer to Republican", "Neither", "Closer to Democratic"],
    )

    survey.add_mc_question(
        "When it comes to politics, do you usually think of yourself as…",
        [
            "Extremely Liberal",
            "Liberal",
            "Slightly Liberal",
            "Moderate, Middle of the Road",
            "Slightly Conservative",
            "Conservative",
            "Extremely Conservative",
        ],
    )

    survey.add_mc_question(
        "Thinking about the 2024 U.S. Presidential election, which candidate "
        "did you support or prefer?",
        [
            "Donald Trump",
            "Kamala Harris",
            "Someone else",
            "I did not support or prefer any particular candidate",
        ],
    )

    survey.add_mc_question(
        "Thinking about the 2020 U.S. Presidential election, which candidate "
        "did you support or prefer?",
        [
            "Donald Trump",
            "Joe Biden",
            "Someone else",
            "I did not support or prefer any particular candidate",
            "I do not remember",
        ],
    )

    survey.add_mc_question(
        "Were you or someone close to you negatively affected by one of "
        "President Donald Trump's immigration policies during his first term, "
        "from 2017 to 2021?",
        [
            "Yes, I was personally affected.",
            "Yes, someone close to me was affected.",
            "Yes, both I and someone close to me were affected.",
            "No, neither I nor anyone close to me was affected.",
        ],
    )

    survey.add_matrix_question(
        "Here are characteristics that may or may not apply to you. Please "
        "indicate the extent to which you agree or disagree with each "
        "statement.",
        [
            "I see myself as anxious, easily upset",
            "I feel threatened easily.",
            "I worry about things.",
            "I am afraid of many things.",
        ],
        [
            "Strongly disagree",
            "Disagree",
            "Somewhat Disagree",
            "Neither agree nor disagree",
            "Somewhat Agree",
            "Agree",
            "Strongly Agree",
        ],
    )

    likert5_worry = [
        "Extremely worried",
        "Very worried",
        "Moderately worried",
        "A little worried",
        "Not at all worried",
    ]
    survey.add_mc_question(
        "How worried are you about losing your job in the near future?",
        likert5_worry,
    )
    survey.add_mc_question(
        "So far as you and your family are concerned, how worried are you "
        "about your current financial situation?",
        likert5_worry,
    )
    survey.add_mc_question(
        "Thinking about your personal economic being, how hopeful do you feel?",
        [
            "Extremely hopeful",
            "Very hopeful",
            "Moderately hopeful",
            "A little hopeful",
            "Not at all hopeful",
        ],
    )

    survey.add_te_question(
        "Imagine that we roll a fair, six-sided die 1,000 times. Out of 1,000 "
        "rolls, how many times would the die come up even (2, 4, or 6)?"
    )
    survey.add_te_question(
        "In the BIG BUCKS LOTTERY, the chance of winning a $10.00 prize is 1%. "
        "If 1,000 people each buy a single ticket, how many people do you "
        "think would win a $10.00 prize?"
    )
    survey.add_te_question(
        "In the ACME PUBLISHING SWEEPSTAKES, the chance of winning a car is "
        "1 in 1,000. What percentage of tickets win a car?"
    )

    survey.add_matrix_question(
        "Now, please indicate how much you worry, if at all, about the impact "
        "of the number of immigrants in America on each of the following:",
        [
            "Crime rates",
            "National economy",
            "Social benefits and services",
            "American culture",
        ],
        [
            "Not at all worried",
            "A little worried",
            "Moderately worried",
            "Very worried",
            "Extremely worried",
        ],
    )

    survey.add_mc_question(
        "How much do you agree that discrimination against Whites has become "
        "as big a problem as discrimination against racial minorities?",
        [
            "Strongly agree",
            "Agree",
            "Somewhat agree",
            "Neither agree nor disagree",
            "Somewhat disagree",
            "Disagree",
            "Strongly disagree",
        ],
    )

    out_path = _outputs_dir() / "political_attitudes_survey.qsf"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(survey.get_qsf_json(indent=2))
    print(f"✓ {out_path.name}")


def build_occupation_immigration() -> None:
    survey = QSFGenerator(
        survey_name="Occupation & Immigration Perceptions Survey",
        survey_owner_id="UR_me",
        survey_brand_id="myuni",
        creator_id="UR_me",
    )

    survey.question_id_counter = 16

    survey.add_mc_question(
        "Which of the following best describes your occupation? (Select one)",
        [
            "Management Occupations (11-0000)",
            "Business and Financial Operations Occupations (13-0000)",
            "Computer and Mathematical Occupations (15-0000)",
            "Architecture and Engineering Occupations (17-0000)",
            "Life, Physical, and Social Science Occupations (19-0000)",
            "Community and Social Service Occupations (21-0000)",
            "Legal Occupations (23-0000)",
            "Education, Training, and Library Occupations (25-0000)",
            "Arts, Design, Entertainment, Sports, and Media Occupations (27-0000)",
            "Healthcare Practitioners and Technical Occupations (29-0000)",
            "Protective Service Occupations (33-0000)",
            "Food Preparation and Serving Related Occupations (35-0000)",
            "Building and Grounds Cleaning and Maintenance Occupations (37-0000)",
            "Personal Care and Service Occupations (39-0000)",
            "Sales and Related Occupations (41-0000)",
            "Office and Administrative Support Occupations (43-0000)",
            "Farming, Fishing, and Forestry Occupations (45-0000)",
            "Construction and Extraction Occupations (47-0000)",
            "Installation, Maintenance, and Repair Occupations (49-0000)",
            "Production Occupations (51-0000)",
            "Transportation and Material Moving Occupations (53-0000)",
            "Other (please specify)",
        ],
    )

    survey.add_mc_question(
        "What best describes your specific field? (Select one)",
        [
            "Computer and Information Research Scientists (15-1111)",
            "Computer Systems Analysts (15-1121)",
            "Information Security Analysts (15-1122)",
            "Software Developers, Applications (15-1132)",
            "Software Developers, Systems Software (15-1133)",
            "Web Developers (15-1134)",
            "Database Administrators (15-1141)",
            "Network and Computer Systems Administrators (15-1142)",
            "Computer Network Architects (15-1143)",
            "Computer Programmers (15-1131)",
            "Other (please specify)",
        ],
    )

    survey.add_mc_question(
        "What is your specific job role? (Select one)",
        [
            "Mobile App Developer",
            "Full-Stack Developer",
            "Back-End Developer",
            "Front-End Developer",
            "Embedded Systems Developer",
            "Game Developer",
            "Enterprise Software Developer",
            "Cloud Computing Developer",
            "AI/Machine Learning Engineer",
            "Other (please specify)",
        ],
    )

    survey.add_mc_question(
        "So that we know you are paying attention, please ignore the question "
        "on the screen and select the option “Often”.\n\nHow often do you dine out?",
        ["Never", "Hardly ever", "Sometimes", "Often", "Very often"],
    )

    extent = ["Not at all.", "Slightly.", "Moderately.", "Considerably.", "Extremely."]
    survey.add_mc_question(
        "To what extent, if at all, do you believe that the current number of "
        "immigrants in the country makes it harder for people already in the "
        "United States to find or keep a job?",
        extent,
    )
    survey.add_mc_question(
        "To what extent, if at all, do you believe that the current number of "
        "immigrants in the country makes it harder for you personally to find "
        "or keep a job?",
        extent,
    )

    survey.add_te_question(
        "What percentage of the U.S. workforce consists of immigrants? (open %)",
        selector="SL",
    )
    survey.add_te_question(
        "What percentage of your state's workforce consists of immigrants? (open %)",
        selector="SL",
    )
    survey.add_te_question(
        "What percentage of the workforce in Computer and Mathematical Occupations in the country consists of immigrants? (open %)",
        selector="SL",
    )
    survey.add_te_question(
        "What percentage of Software Developers, Applications in the country consist of immigrants? (open %)",
        selector="SL",
    )

    survey.add_db_question(
        "<b>Understanding Our Workforce</b><br>"
        "The number of immigrants in the workforce is a common worry among people "
        "in the country.<br><br>"
        "Most Americans, including Republicans and Democrats, believe that having "
        "correct and accurate information is important to making sound judgments "
        "and effective policy opinions. Knowing the facts helps us all, and we are "
        "committed to giving you the correct information.<br><br>"
        "To help you get an accurate picture, here is what official <b>2025</b> data "
        "from the nonpartisan U.S. Census Bureau indicates:<br>"
        "• Immigrants make up <i>X%</i> of all workers in the country.<br>"
        "• Immigrants make up <i>X%</i> of all workers in your state.",
    )

    survey.add_db_question(
        "Now, we want you to see the differences between what <b>you believe</b> "
        "about the number of immigrants in the workforce and the U.S. Census "
        "Bureau’s figures.<br><br>"
        "You said that <i>XX%</i> of the U.S. workforce consists of immigrants.<br>"
        "Yet, according to the U.S. Census Bureau, <i>XX%</i> of the U.S. "
        "workforce consists of immigrants.<br><br>"
        "<b>Comparative bar graph:</b><br>{Dynamic Bar Chart}<br><br>"
        "You said that <i>XX%</i> of your state's workforce consists of immigrants.<br>"
        "Yet according to the U.S. Census Bureau, <i>XX%</i> of your state's "
        "workforce consists of immigrants.<br><br>"
        "<b>Comparative bar graph:</b><br>{Dynamic Bar Chart}<br><br>"
        "<i>Source: U.S. Census Bureau (2025 American Community Survey)</i>",
    )

    out_path = _outputs_dir() / "occupation_immigration_survey.qsf"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(survey.get_qsf_json(indent=2))
    print(f"✓ {out_path.name}")


def build_immigration_workforce() -> None:
    survey = QSFGenerator(
        survey_name="Immigration Workforce Perceptions",
        survey_owner_id="UR_me",
        survey_brand_id="myuni",
        creator_id="UR_me",
    )
    survey.question_id_counter = 28

    survey.add_te_question("What percentage of the U.S. workforce consists of immigrants? (open %)")
    survey.add_te_question(
        "What percentage of [Respondent’s State]’s workforce consists of immigrants? (open %)")
    survey.add_te_question(
        "What percentage of the workforce in Computer and Mathematical Occupations in the country consists of immigrants? (open %)")
    survey.add_te_question(
        "What percentage of Software Developers, Applications in the country consist of immigrants? (open %)")

    survey.add_mc_question(
        "Did the U.S. Census Bureau's percentages of immigrants in the workforce match your initial perceptions?",
        [
            "Yes, they were about the same.",
            "No, the percentages were lower than I thought.",
            "No, the percentages were higher than I thought.",
            "I am not sure.",
        ],
    )

    survey.add_mc_question(
        "How much do you believe the cited source (U.S. Census Bureau) is trustworthy?",
        [
            "Extremely trustworthy",
            "Very trustworthy",
            "Moderately trustworthy",
            "A little trustworthy",
            "Not at all trustworthy",
        ],
    )

    likert5 = [
        "Extremely worried",
        "Very worried",
        "Moderately worried",
        "A little worried",
        "Not at all worried",
    ]
    survey.add_mc_question(
        "How worried are you about losing your job in the near future?", likert5
    )
    survey.add_mc_question(
        "So far as you and your family are concerned, how worried are you about your current financial situation?",
        likert5,
    )
    survey.add_mc_question(
        "Thinking about your personal economic being, how hopeful do you feel?",
        [
            "Extremely hopeful",
            "Very hopeful",
            "Moderately hopeful",
            "A little hopeful",
            "Not at all hopeful",
        ],
    )

    five_pt = [
        "1. Not at all.",
        "2. Slightly.",
        "3. Moderately.",
        "4. Considerably.",
        "5. Extremely.",
    ]
    survey.add_mc_question(
        "To what extent, if at all, do you believe that the current number of immigrants in the country makes it harder for people already in the United States to find or keep a job?",
        five_pt,
    )
    survey.add_mc_question(
        "To what extent, if at all, do you believe that the current number of immigrants in the country makes it harder for you personally to find or keep a job?",
        five_pt,
    )

    survey.add_mc_question(
        "Overall, do you think the number of immigrants currently living in the United States is good or bad for the nation’s economy?",
        ["Good", "Neither good nor bad", "Bad"],
    )
    survey.add_mc_question(
        "How [bad/good] do you think the number of immigrants currently living in the United States is for the nation’s economy?",
        ["Extremely [bad/good]", "Very [bad/good]", "Slightly [bad/good]"],
    )

    survey.add_mc_question(
        "Are you satisfied or dissatisfied with the level of immigration today?",
        ["Satisfied", "Neither satisfied nor dissatisfied", "Dissatisfied"],
    )
    survey.add_mc_question(
        "How [satisfied/dissatisfied] are you with the level of immigration today?",
        [
            "Very [satisfied/dissatisfied]",
            "Somewhat [satisfied/dissatisfied]",
            "A little [satisfied/dissatisfied]",
        ],
    )
    survey.add_mc_question(
        "Would you feel comfortable or uncomfortable having an immigrant as a work colleague?",
        ["Comfortable", "Neither comfortable nor uncomfortable", "Uncomfortable"],
    )
    survey.add_mc_question(
        "How [comfortable/uncomfortable] would you be having an immigrant as a work colleague?",
        [
            "Very [comfortable/uncomfortable]",
            "Somewhat [comfortable/uncomfortable]",
            "A little [comfortable/uncomfortable]",
        ],
    )

    survey.add_matrix_question(
        "Now, please indicate to what extent you agree or disagree with each of the following statements.",
        [
            "The government should adopt a guest worker program that allows unauthorized immigrants to remain in the United States to work, but only for a limited amount of time.",
            "All unauthorized immigrants living in the United States should be given a chance to keep their jobs and eventually apply for legal status.",
            "The government should provide a path to citizenship for unauthorized immigrants who obey the law, pay a fine, are up to date on their taxes, and pass security checks",
            "Immigrants should have the same rights to social benefits and services as citizens immediately upon arrival.",
            "Federal spending on financial assistance to immigrants should be increased.",
        ],
        [
            "Strongly Agree",
            "Agree",
            "Somewhat Agree",
            "Neither agree nor disagree",
            "Somewhat Disagree",
            "Disagree",
            "Strongly Disagree",
        ],
    )

    survey.add_te_question(
        "I'd like to get your feelings toward immigrants in America. Using a 0–100 feeling "
        "thermometer where 50 = neutral, what score would you give?",
        selector="SL",
    )

    out_path = _outputs_dir() / "immigration_survey.qsf"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(survey.get_qsf_json(indent=2))
    print(f"✓ {out_path.name}")


def build_automation_risk() -> None:
    survey = QSFGenerator(
        survey_name="Automation Risk Survey",
        survey_owner_id="UR_me",
        survey_brand_id="myuni",
        creator_id="UR_me",
    )
    survey.question_id_counter = 47

    survey.add_te_question(
        "How willing are you to take risks in general? (0 = Completely unwilling, 10 = Very willing)<br>"
        "<b>Please enter a number from 0 to 10:</b>"
    )
    survey.add_db_question(
        "<p><b>Now please imagine the following situation:</b></p>"
        "<p>You can choose between a <b>sure payment</b> and a <b>draw</b> with a 50 % chance of receiving <b>[$X]</b> "
        "and a 50 % chance of receiving nothing.</p>"
        "<p>We will present <b>five</b> different versions of this situation. In each one, tell us which option you would "
        "choose if this were a real decision.</p>"
        "<p><i>Option A:</i> 50 % chance to receive <b>[$X]</b>, 50 % chance of nothing<br>"
        "<i>Option B:</i> A sure payment amount (adjusted each round)</p>"
        "<p>The sure payment updates based on your previous choices to estimate your certainty equivalent (CE).</p>"
    )
    for rnd in range(1, 6):
        survey.add_mc_question(
            f"Round {rnd}: Which option would you choose?",
            [
                "Option A – 50 % chance to receive [$X], 50 % chance of nothing",
                "Option B – A sure payment of [$Y]",
            ],
        )

    survey.add_te_question(
        "How willing are you to give up some income today in order to receive more income in 12 months? "
        "(0 = Completely unwilling, 10 = Very willing)<br>"
        "<b>Please enter a number from 0 to 10:</b>",
    )
    survey.add_db_question(
        "<p><b>Now imagine the following situation:</b></p>"
        "<p>You can choose between getting some money <b>today</b> or getting a larger amount in <b>12 months</b>.</p>"
        "<p>We will present <b>five</b> different versions. In each one, tell us which option you would choose if this were a real decision.</p>",
    )

    survey.add_matrix_question(
        "Now thinking about your job, how much do you agree or disagree with the following statements?",
        [
            "I feel anxious about losing my job due to automation.",
            "I should proactively learn new skills to adapt to automation.",
            "I believe my job is at high risk of being automated in the next 5 years.",
        ],
        [
            "Strongly Agree",
            "Agree",
            "Somewhat Agree",
            "Neither agree nor disagree",
            "Somewhat Disagree",
            "Disagree",
            "Strongly Disagree",
        ],
    )
    survey.add_matrix_question(
        "How supportive are you of the following policies to address automation's workforce impact?",
        [
            "Expanding unemployment benefits and income subsidies.",
            "Introducing stricter regulations on AI deployment, such as requiring companies to undergo ethical AI reviews.",
            "Funding retraining programs to help workers transition to new careers.",
            "Strengthening labor protections in AI-exposed industries.",
            "Limiting the number of jobs that AI can automate within companies.",
        ],
        [
            "1 – Strongly Oppose",
            "2 – Oppose",
            "3 – Slightly Oppose",
            "4 – Neutral (Neither Oppose Nor Support)",
            "5 – Slightly Support",
            "6 – Support",
            "7 – Strongly Support",
        ],
    )

    out_path = _outputs_dir() / "automation_risk_survey.qsf"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(survey.get_qsf_json(indent=2))
    print(f"✓ {out_path.name}")


def build_friends_and_politics() -> None:
    survey = QSFGenerator(
        survey_name="Friends and Politics",
        survey_owner_id="UR_me",
        survey_brand_id="myuni",
        creator_id="UR_me",
    )
    survey.question_id_counter = 77

    friend_scale = [
        "None of them",
        "Almost none of them",
        "A few of them",
        "About half of them",
        "Most of them",
        "Almost all of them",
        "All of them",
        "Don't know",
    ]
    survey.add_mc_question(
        "How many of your close friends are politically conservative?", friend_scale
    )
    survey.add_mc_question(
        "How many of your close friends are politically liberal?", friend_scale
    )
    survey.add_mc_question(
        "How many of your close friends are politically moderate?", friend_scale
    )

    likert5 = ["Not at all", "Slightly", "Moderately", "Much", "Very much"]
    survey.add_mc_question(
        "Earlier you mentioned that your political views are [insert ideology rating – Q3]. "
        "How much do your political views reflect your moral beliefs and convictions?",
        likert5,
    )
    survey.add_mc_question(
        "How much do your political views come from your fundamental beliefs about right and wrong?",
        likert5,
    )

    survey.add_mc_question(
        "What is your gender?", ["Male", "Female", "Other", "Prefer not to say"]
    )
    survey.add_mc_question(
        "What is your race or ethnicity? (Select all that apply)",
        [
            "White",
            "Black or African American",
            "Hispanic or Latino",
            "Asian",
            "American Indian or Alaska Native",
            "Native Hawaiian or Other Pacific Islander",
            "Other (please specify)",
            "Prefer not to say",
        ],
        selector="MAVR",
    )
    survey.add_te_question(
        "What is your age? Please enter your age in years (18 – 65; enter 65 if 65 or older).",
        selector="SL",
    )
    survey.add_mc_question(
        "What is the highest level of school you have completed or the highest degree you have received?",
        [
            "Less than high school diploma",
            "High school diploma or equivalent",
            "Some college",
            "Bachelor’s degree",
            "Graduate degree",
        ],
    )
    survey.add_mc_question(
        "Thinking about your life these days, do you ever attend religious services, apart from occasional weddings, "
        "baptisms or funerals?",
        [
            "Every week",
            "Almost every week",
            "Once or twice a month",
            "A few times a year",
            "Never, but I am religious",
            "Never, I am not religious",
        ],
    )

    out_path = _outputs_dir() / "friends_and_politics_survey.qsf"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(survey.get_qsf_json(indent=2))
    print(f"✓ {out_path.name}")


def main():
    print("Building QSF files …")
    build_political_attitudes()
    build_occupation_immigration()
    build_immigration_workforce()
    build_automation_risk()
    build_friends_and_politics()
    print("All surveys generated successfully!")


if __name__ == "__main__":
    main()
