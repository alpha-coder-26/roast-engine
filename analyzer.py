
import random
from roast_data import roasts


# Category connected to each question
categories = [
    "sleep",
    "assignment",
    "exam",
    "classroom",
    "exam",
    "exam",
    "attendance",
    "classroom",
    "exam",
    "classroom",
    "group_project"
]


# How much each answer contributes to the roast score
answer_scores = [
    [0, 2, 3, 5],
    [0, 2, 4, 5],
    [0, 2, 3, 4],
    [0, 1, 3, 2],
    [0, 2, 3, 4],
    [0, 2, 4, 3],
    [0, 3, 4, 5],
    [0, 2, 3, 4],
    [0, 2, 3, 4],
    [0, 2, 3, 4],
    [1, 0, 3, 5]
]


# Personality verdicts
verdicts = [
    {
        "title": "THE WALKING DEADLINE",
        "opening": "A student who treats every deadline like a personal challenge.",
        "roast": "Your assignments are permanently under construction. Your deadlines have started developing anxiety. You don't plan your work; you wait for panic to become your project manager.",
        "judgement": "YOU ARE NOT A STUDENT. YOU ARE A DEADLINE WITH A COLLEGE ID CARD."
    },
    {
        "title": "THE HUMAN SNOOZE BUTTON",
        "opening": "A rare species that considers waking up an optional activity.",
        "roast": "Your alarm has tried everything. Sound, vibration, emotional support. Nothing works. Your bed has officially become your academic headquarters, and your morning routine is a negotiation that never ends.",
        "judgement": "YOUR ALARM HAS MORE AMBITION THAN YOUR ENTIRE MORNING."
    },
    {
        "title": "THE ACADEMIC GHOST",
        "opening": "A student whose campus appearances are still being verified.",
        "roast": "Your attendance is questionable, your classroom presence is legendary for all the wrong reasons, and your professor probably recognises your name from the shortage list rather than the classroom.",
        "judgement": "YOU ARE ENROLLED IN COLLEGE. YOUR PRESENCE IS STILL UNDER INVESTIGATION."
    },
    {
        "title": "THE CERTIFIED CONFUSION",
        "opening": "A student who has successfully turned every simple situation into a complicated one.",
        "roast": "You have 11 questions, 4 options each, and somehow every decision looks like a difficult engineering problem. Your brain doesn't process information. It opens 27 tabs and crashes.",
        "judgement": "YOUR BRAIN IS NOT LOADING. IT IS STILL INSTALLING THE BASICS."
    },
    {
        "title": "THE LAST-MINUTE LEGEND",
        "opening": "A student who believes preparation should begin at the exact moment it becomes impossible.",
        "roast": "You don't prepare early because apparently time management is a fictional concept. Your exam strategy is to learn an entire semester while everyone else is revising. Even your textbook is surprised when you open it.",
        "judgement": "YOU DON'T BEAT DEADLINES. YOU ARRIVE AT THEIR FUNERAL."
    },
    {
        "title": "THE GROUP PROJECT GHOST",
        "opening": "A team member whose contribution is still being searched for.",
        "roast": "You have created the group, selected the display picture, and sent three motivational messages. Unfortunately, the project itself is still waiting for your contribution. Your teammates have started considering individual projects.",
        "judgement": "YOUR BIGGEST PROJECT CONTRIBUTION IS HAVING A WHATSAPP ACCOUNT."
    },
    {
        "title": "THE BACKBENCH CEO",
        "opening": "A student who has established an independent kingdom in the last row.",
        "roast": "You have a permanent seat, a loyal team, and absolutely no intention of becoming academically visible. Your classroom activities are impressive, provided the subject is not actually being taught.",
        "judgement": "YOU ARE THE CEO OF A COMPANY THAT PRODUCES ZERO NOTES."
    },
    {
        "title": "THE CONFIDENT DISASTER",
        "opening": "A student whose confidence is significantly ahead of their preparation.",
        "roast": "You enter every exam with the confidence of a topper and the preparation of someone who discovered the syllabus yesterday. Your handwriting is convincing, but unfortunately the examiner can read.",
        "judgement": "YOUR CONFIDENCE HAS PASSED. YOUR ANSWERS ARE STILL WAITING FOR RESULTS."
    },
    {
        "title": "THE PROFESSOR'S MYSTERY",
        "opening": "A student who has made eye contact with education but never established a connection.",
        "roast": "You look at the professor, the professor looks at you, and both sides silently agree not to make this awkward. Your academic relationship is currently limited to attendance calls and surprise questions.",
        "judgement": "YOUR PROFESSOR KNOWS YOUR FACE. YOUR ANSWER IS STILL UNKNOWN."
    },
    {
        "title": "THE COLLEGE LEGEND",
        "opening": "A student who has become unforgettable, mostly for reasons nobody can explain.",
        "roast": "You have turned ordinary college life into a collection of incidents. Your attendance, assignments, group projects and exam preparation deserve separate investigation departments. The faculty has stories. Your classmates have evidence.",
        "judgement": "NOT A TOPPER. NOT A BACKBENCHER. A FULL-TIME CAMPUS INCIDENT."
    },
    {
        "title": "THE ACADEMIC MIRACLE",
        "opening": "A surprisingly organised student surrounded by questionable circumstances.",
        "roast": "You actually try to keep things under control. Unfortunately, your surroundings seem determined to test your patience. You're doing the work while everyone else is waiting for a miracle.",
        "judgement": "YOU ARE THE ONLY FUNCTIONING SOFTWARE IN A CLASS FULL OF ERROR MESSAGES."
    }
]


def analyse_answers(answers, student_name):

    total_score = 0
    category_scores = {}

    # Calculate category scores
    for i, answer in enumerate(answers):

        category = categories[i]
        score = answer_scores[i][answer]

        total_score += score

        if category not in category_scores:
            category_scores[category] = 0

        category_scores[category] += score

    # Convert score to percentage
    roast_score = round((total_score / 47) * 100)

    # Find the weakest category
    weakest_category = max(
        category_scores,
        key=category_scores.get
    )

    # Select personality based on answer patterns
    if answers[10] == 3:
        personality = verdicts[5]

    elif answers[6] >= 2:
        personality = verdicts[2]

    elif answers[0] >= 2:
        personality = verdicts[1]

    elif answers[1] >= 2:
        personality = verdicts[0]

    elif answers[5] >= 2:
        personality = verdicts[4]

    elif answers[3] == 2:
        personality = verdicts[6]

    elif answers[8] >= 2:
        personality = verdicts[8]

    elif roast_score >= 75:
        personality = verdicts[3]

    elif roast_score >= 50:
        personality = verdicts[7]

    elif roast_score >= 30:
        personality = verdicts[9]

    else:
        personality = verdicts[10]

    # Select roast lines from relevant categories
    selected_roasts = []

    sorted_categories = sorted(
        category_scores,
        key=category_scores.get,
        reverse=True
    )

    for category in sorted_categories[:3]:

        selected_roasts.extend(
            random.sample(roasts[category], 2)
        )

    # Create five observations
    observations = [
        f"Sleep management: {category_scores.get('sleep', 0)} chaos points",
        f"Assignment discipline: {category_scores.get('assignment', 0)} chaos points",
        f"Exam preparation: {category_scores.get('exam', 0)} chaos points",
        f"Attendance record: {category_scores.get('attendance', 0)} chaos points",
        f"Group project behaviour: {category_scores.get('group_project', 0)} chaos points"
    ]

    # Weakest category name
    category_names = {
        "sleep": "SLEEP MANAGEMENT",
        "assignment": "ASSIGNMENT DISCIPLINE",
        "exam": "EXAM PREPARATION",
        "classroom": "CLASSROOM BEHAVIOUR",
        "attendance": "ATTENDANCE",
        "group_project": "GROUP PROJECT BEHAVIOUR"
    }

    return {
        "name": student_name,
        "score": roast_score,
        "weakest": category_names[weakest_category],
        "personality": personality,
        "roasts": selected_roasts,
        "observations": observations
    }
