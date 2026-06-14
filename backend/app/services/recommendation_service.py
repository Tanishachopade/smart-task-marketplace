from app.models.worker import Worker
from app.models.task import Task


def recommend_workers(
    task: Task,
    workers: list[Worker]
):

    recommendations = []

    task_title = task.title.lower()

    for worker in workers:

        score = (
            worker.rating
            +
            worker.experience
        )

        # Category Match
        if worker.category.lower() == task.category.lower():

            score += 20

        # Difficulty Match
        if task.difficulty == "Easy":

            score += 5

        elif task.difficulty == "Medium":

            if worker.experience >= 3:

                score += 10

        elif task.difficulty == "Hard":

            if worker.experience >= 5:

                score += 15

        # Skill Match
        worker_skills = worker.skills.lower().split(",")

        for skill in worker_skills:

            skill = skill.strip()

            if skill in task_title:

                score += 10

        recommendations.append(
            {
                "worker": worker,
                "score": score
            }
        )

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations[:3]