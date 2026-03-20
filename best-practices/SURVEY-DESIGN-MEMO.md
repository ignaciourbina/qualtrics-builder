# Survey Design Memo: Question Wording and Response Scale Best Practices

## 1. Key Concepts and Known Biases

Before designing or reviewing a survey instrument, researchers should be familiar with the following response biases. Each represents a documented, systematic tendency for respondents to answer inaccurately — not because of the construct being measured, but because of how the instrument is built or administered.

**Response bias** is the umbrella term for any tendency of participants to respond inaccurately or falsely to survey questions. It is distinct from sampling bias. Response biases are driven by the fact that respondents are not passive — they actively interpret the question, the context, and the perceived expectations of the researcher before selecting an answer. Almost any aspect of a survey's design can trigger response bias, and critically, surveys affected by it can still show high reliability, masking the problem.

**Acquiescence bias** ("yea-saying") is the tendency for respondents to agree with statements regardless of content. A respondent exhibiting this bias might endorse both "I prefer to spend time with others" and "I prefer to spend time alone" in the same survey. It may stem from a desire to appear agreeable to the researcher, or from cognitive shortcuts where the respondent recalls only information that supports endorsement. Its counterpart, "nay-saying," is the tendency to disagree with all statements.

**Social desirability bias** is the tendency for respondents to answer in ways that make them look favorable — over-reporting good behavior or under-reporting undesirable behavior. The strength of this bias depends heavily on the social norms of the population being studied. Research has found that social desirability can account for 10–70% of the variance in participant responses, making it one of the most impactful forms of response bias.

**Extreme responding** is the tendency to select only the endpoints of a response scale (e.g., only "strongly agree" or "strongly disagree"), ignoring intermediate options. Research links this tendency to cultural background — respondents from the Middle East and Latin America are more prone to it, while those from East Asia and Western Europe are less so — and to education level.

**Demand characteristics** refer to changes in respondent behavior that arise simply from being part of a study. Respondents may try to guess the hypothesis and behave accordingly, or may tolerate tasks and provide answers they would not accept outside an experimental setting. The researcher's demeanor, the setting, and even rumors about the study can all trigger this effect.

**Question order bias** occurs when earlier questions alter how respondents interpret or answer later ones. A well-documented example: asking whether communist reporters should be allowed into the U.S. yielded a 37 percentage-point difference in "yes" responses depending on whether respondents had first been asked whether American reporters should be allowed into communist countries. Earlier items can establish norms of fairness, prime particular frames of reference, or create part-whole contrast effects.

**Courtesy bias** is the tendency to withhold negative opinions out of politeness toward the questioner. It is especially prevalent in face-to-face or phone-based data collection and has been found to be more pronounced in certain cultural contexts, including East Asian and Hispanic populations.

---

## 2. Common Problems with Question Wording

The following are practical pitfalls to watch for when writing survey items. Each one can introduce bias or make responses uninterpretable.

**Double-barreled questions** ask about two things at once ("How satisfied are you with the speed and accuracy of the service?"). If the respondent feels differently about each, no valid answer exists. Every item should address exactly one idea.

**Leading questions** suggest a particular answer through their framing ("Don't you think class sizes are too large?"). Respondents are nudged toward the implied position rather than locating their own.

**Loaded questions** contain emotionally charged or judgmental language that influences responses. Even a single evaluative word — "excessive," "merely," "critical" — can shift the distribution of answers.

**Vague or unclear questions** are too general or ambiguous to produce interpretable responses. "How do you feel about your university's policies?" lacks the specificity needed for respondents to answer consistently. Name the policy domain, time frame, and scope explicitly.

**Negatively worded questions** cause confusion because respondents must mentally reverse the logic ("I do not feel that the program is ineffective"). This is distinct from reverse-coded items, which are useful for detecting acquiescence — the issue here is convoluted phrasing that increases cognitive load and error.

**Assumption-based questions** presuppose something about the respondent that may not be true ("How has the new policy affected your workflow?" assumes awareness of the policy). Use filter or branching items to verify assumptions before asking follow-up questions.

**Hypothetical scenario questions** ask respondents to predict their behavior in situations they have not experienced. These often produce unreliable responses because people are poor predictors of their own future behavior. Where possible, ask about actual past experience instead.

**Jargon and technical language** unfamiliar to the target population leads to confusion, guessing, or non-response. Pilot the instrument with representative respondents and replace any terms that are not immediately understood.

**Sensitive personal questions** about topics such as income, health, substance use, or illegal behavior can increase non-response or trigger social desirability bias. Place sensitive items later in the survey, use indirect questioning techniques (e.g., randomized response), and assure confidentiality explicitly.

**Asymmetric framing** occurs when a question names only one side of an issue ("To what extent do you support expanding the budget?"). Symmetric framing — "To what extent do you support or oppose expanding the budget?" — signals that both directions are equally acceptable.

---

## 3. Response Scale Design

### 3.1 Balance the Scale

A response scale should offer an equal number of options on each side of the conceptual midpoint. Scales like "Excellent / Very Good / Good / Fair / Poor" are asymmetric — three positive options, one ambiguous, one negative — and systematically inflate positive responses. A balanced alternative: "Very satisfied / Somewhat satisfied / Neither satisfied nor dissatisfied / Somewhat dissatisfied / Very dissatisfied." As a quick test: if you removed the labels and kept only the positions, a respondent should not be able to tell which direction the scale favors.

### 3.2 Acknowledge Non-Uniform Psychological Spacing

Respondents do not experience the intervals between scale points as equal, even when numerical labels suggest they should. The jump from "agree" to "strongly agree" typically feels larger than the jump from "slightly agree" to "agree," because endpoints carry a sense of absoluteness. The midpoint is often psychologically ambiguous — it can reflect genuine neutrality, indifference, or confusion. This means: (a) be cautious about treating ordinal Likert data as interval data without acknowledging this assumption; and (b) during design, pilot-test verbal anchors with a small group, asking them to rate the perceived distance between adjacent labels.

### 3.3 Choose the Number of Scale Points Deliberately

There is no universally correct number, but the choice matters. Two to three points compress meaningful variation. Ten or more introduce noise because respondents cannot reliably distinguish that many levels of a subjective state. Five to seven points is a commonly recommended range for most attitudinal measures. An odd number includes a midpoint for genuine neutrality but can also become a refuge for disengaged respondents; an even number forces a directional lean but may frustrate truly neutral respondents. Justify the choice in your methods section.

### 3.4 Label All Scale Points

Scales that label only the endpoints (e.g., 1 = "Not at all," 7 = "Extremely") leave the intermediate points open to idiosyncratic interpretation. Labeling every point — even with simple terms like "slightly," "moderately," "very" — reduces measurement error and improves comparability across respondents.

### 3.5 Keep Scales Consistent Within a Survey

Switching between different scale formats, numbers of points, or endpoint labels across sections increases cognitive load and introduces method variance. Use a consistent format within each survey block. When switching is necessary (e.g., from agreement to frequency), signal the change with a brief instruction.

### 3.6 Mix Item Direction to Detect Acquiescence

If all items are worded so that "agree" means more of the construct, acquiescence bias will inflate scores. Including a mix of positively and negatively keyed items lets you detect and partially control for this tendency. Ensure that reverse-coded items are clearly worded — confusing phrasing should not be mistaken for meaningful variance.

### 3.7 Include Opt-Out Options Where Appropriate

Omitting "Not applicable" or "Don't know" forces respondents to select a substantive answer when none fits, adding noise. Including them can invite disengagement on effortful items. A reasonable default: offer "Not applicable" when the question may genuinely not apply to everyone, and "Don't know" when factual knowledge is required. Monitor the rate of these responses as a data quality check.

---

## 4. Quick-Reference Checklist

Before fielding a survey, review each item against the following:

1. Does the question ask about exactly one thing?
2. Is the wording neutral — free of leading terms, loaded language, and embedded assumptions?
3. Is the time frame, scope, and frequency anchor concrete and explicit?
4. Is the language accessible to the target population (no unexplained jargon)?
5. Is the response scale balanced, with equal options on both sides?
6. Are all scale points labeled?
7. Does the number of points match the construct's granularity and the population's ability to discriminate?
8. Is the scale format consistent within each survey block?
9. Are positively and negatively keyed items mixed?
10. Has the instrument been piloted using cognitive interviews with representative respondents?

---

## Suggested Further Reading

* Krosnick, J. A., & Presser, S. (2010). Question and questionnaire design. In *Handbook of Survey Research* (2nd ed.). Emerald.
* Tourangeau, R., Rips, L. J., & Rasinski, K. (2000).  *The Psychology of Survey Response* . Cambridge University Press.
* Schwarz, N. (1999). Self-reports: How the questions shape the answers.  *American Psychologist* , 54(2), 93–105.
* Furnham, A. (1986). Response bias, social desirability and dissimulation.  *Personality and Individual Differences* , 7(3), 385–400.
* Nederhof, A. J. (1985). Methods of coping with social desirability bias: A review.  *European Journal of Social Psychology* , 15(3), 263–280.
