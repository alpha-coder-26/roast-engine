import random
from roast_data import roasts

categories = ["sleep", "assignment", "exam", "classroom", "exam", "exam",
              "attendance", "classroom", "exam", "classroom", "group_project"]

answer_scores = [
    [0, 2, 3, 5], [0, 2, 4, 5], [0, 2, 3, 4], [0, 1, 3, 2],
    [0, 2, 3, 4], [0, 2, 4, 3], [0, 3, 4, 5], [0, 2, 3, 4],
    [0, 2, 3, 4], [0, 2, 3, 4], [1, 0, 3, 5]
]

verdicts = [
    ("THE WALKING DEADLINE", "A deadline doesn't scare you. It simply waits for you to notice it.",
     "You operate on a calendar that appears to be several hours behind reality. Your plans are ambitious, your intentions are sincere, and your execution usually arrives after the submission portal closes.",
     "Your greatest academic skill is turning a manageable task into a season finale."),
    ("THE HUMAN SNOOZE BUTTON", "Your relationship with responsibility begins after one more five minutes.",
     "You have negotiated with alarms, timetables and probably your own conscience. Time moves forward, but you remain committed to the idea that the day has only just begun.",
     "If postponing were a subject, you would ask for an extension before the exam."),
    ("THE ACADEMIC GHOST", "People have seen your name on the class list. Evidence of your work is less convincing.",
     "You appear when necessary, disappear when convenient and return with the confidence of someone who was never missing. Your academic footprint is mysterious, but your excuses are remarkably consistent.",
     "Present in spirit, occasionally in class."),
    ("THE CERTIFIED CONFUSION", "You have questions. Unfortunately, some of them are about what the question means.",
     "Your college journey is a live experiment in improvisation. You can look confident while processing absolutely nothing, which is a rare and impressive talent.",
     "Confusion is temporary. Your commitment to it is not."),
    ("THE LAST-MINUTE LEGEND", "Pressure is not your enemy. Apparently, it is your project manager.",
     "You wait until the clock becomes dramatic before discovering your full potential. Somewhere inside you is a productive student, but they only respond to emergencies.",
     "You don't beat deadlines. You negotiate with their final seconds."),
    ("THE GROUP PROJECT GHOST", "Your team has a group chat, a title page and several unanswered questions.",
     "You understand collaboration as a concept, especially the part where everyone sends messages. The actual work distribution may require an independent investigation.",
     "Your contribution is still buffering."),
    ("THE BACKBENCH CEO", "You have established a kingdom, but the syllabus has not recognized its authority.",
     "You know the classroom ecosystem, the best seat, the best escape route and exactly when to look attentive. Your leadership skills are undeniable; your lecture notes remain a developing department.",
     "Chief Executive of Looking Busy."),
    ("THE CONFIDENT DISASTER", "Your confidence arrives early. Your preparation prefers a later bus.",
     "You approach academic challenges with extraordinary belief in yourself. The facts may be missing, but the presentation is strong. You are living proof that confidence and readiness are separate departments.",
     "A bold performance with limited supporting documents."),
    ("THE PROFESSOR'S MYSTERY", "Your professor is still deciding whether you are a topper, a philosopher or a technical issue.",
     "You give just enough signals to keep everyone guessing. Sometimes you look focused; sometimes you look like you are receiving a software update.",
     "Unpredictable, unclassified and somehow still enrolled."),
    ("THE COLLEGE LEGEND", "Your college has stories about you. The attendance office has records.",
     "You have built a distinct campus identity through a combination of confidence, timing and questionable academic decisions. Whether the legend is inspirational or cautionary depends on the department.",
     "Memorable for reasons still under investigation."),
    ("THE ACADEMIC MIRACLE", "Against all available evidence, you may actually have a plan.",
     "There are signs of organisation, effort and academic survival. Do not celebrate too early; consistency is the next challenge. Still, the investigation has found evidence of a functioning student.",
     "A rare case of potential. Handle with care.")
]

def analyse_answers(answers, student_name):
    if len(answers) != 11:
        raise ValueError("Please answer all 11 questions.")

    total_score = sum(answer_scores[i][answers[i]] for i in range(11))
    max_score = sum(max(row) for row in answer_scores)
    roast_score = round((total_score / max_score) * 100)

    category_scores = {}
    for i, category in enumerate(categories):
        category_scores[category] = category_scores.get(category, 0) + answer_scores[i][answers[i]]

    top_categories = sorted(category_scores, key=category_scores.get, reverse=True)[:3]
    # Choose a verdict using the overall score, with a little variation for ties.
    if roast_score < 15:
        verdict_index = 10
    elif roast_score < 28:
        verdict_index = 8
    elif roast_score < 40:
        verdict_index = 6
    elif roast_score < 52:
        verdict_index = 3
    elif roast_score < 64:
        verdict_index = 9
    elif roast_score < 76:
        verdict_index = 7
    elif roast_score < 88:
        verdict_index = 4
    else:
        verdict_index = 0

    # Category-specific overrides make the result feel more connected to answers.
    if category_scores.get("group_project", 0) >= 5:
        verdict_index = 5
    elif category_scores.get("attendance", 0) >= 8:
        verdict_index = 2
    elif category_scores.get("sleep", 0) >= 5:
        verdict_index = 1

    title, opening, roast, judgement = verdicts[verdict_index]
    selected_roasts = []
    for category in top_categories:
        selected_roasts.extend(random.sample(roasts[category], 2))

    observations = [
        f"Your strongest investigation signal is: {top_categories[0].replace('_', ' ').title()}.",
        f"Your overall chaos rating is {roast_score} out of 100.",
        "Your answers suggest that confidence and preparation do not always travel together.",
        "Your college survival strategy deserves further academic observation.",
        "The investigation recommends fewer excuses and slightly more planning."
    ]

    return {
        "student_name": student_name,
        "score": roast_score,
        "title": title,
        "opening": opening,
        "roast": roast,
        "judgement": judgement,
        "top_categories": top_categories,
        "roasts": selected_roasts,
        "observations": observations
    }
