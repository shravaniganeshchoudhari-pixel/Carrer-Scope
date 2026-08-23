import pandas as pd


DATA_PATH = "data/career_skills.csv"


def load_career_skills():
    return pd.read_csv(DATA_PATH)


def get_career_skills(career):
    df = load_career_skills()

    return df[df["career"] == career].copy()


def calculate_skill_gap(current_level, required_level):
    return max(required_level - current_level, 0)


def get_gap_status(gap):
    if gap == 0:
        return "Excellent"
    elif gap == 1:
        return "Minor Gap"
    elif gap == 2:
        return "Moderate Gap"
    else:
        return "High Priority"


def calculate_readiness(current_levels, required_levels):
    if not required_levels:
        return 0

    total_current = sum(current_levels)
    total_required = sum(required_levels)

    score = (total_current / total_required) * 100

    return round(min(score, 100), 2)


def analyze_student(career, student_skills):
    career_df = get_career_skills(career)

    results = []

    for _, row in career_df.iterrows():

        skill = row["skill"]
        required_level = int(row["required_level"])

        current_level = int(student_skills.get(skill, 0))

        gap = calculate_skill_gap(
            current_level,
            required_level
        )

        status = get_gap_status(gap)

        results.append({
            "skill": skill,
            "category": row["category"],
            "current_level": current_level,
            "required_level": required_level,
            "gap": gap,
            "status": status
        })

    result_df = pd.DataFrame(results)

    readiness = calculate_readiness(
        result_df["current_level"].tolist(),
        result_df["required_level"].tolist()
    )

    return result_df, readiness