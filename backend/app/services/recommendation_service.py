from app.models.worker import Worker
from app.models.task import Task


def recommend_workers(
    task: Task,
    workers: list[Worker]
):

    recommendations = []

    task_title = task.title.lower()

    for worker in workers:

        # Base score
        score = (
            worker.rating
            +
            worker.experience
        )

        # --------------------------------
        # Category Match
        # --------------------------------

        if (
            worker.category.name.lower()
            ==
            task.category.name.lower()
        ):

            score += 20


        # --------------------------------
        # Difficulty Match
        # --------------------------------

        if task.difficulty == "Easy":

            score += 5

        elif task.difficulty == "Medium":

            if worker.experience >= 3:

                score += 10

        elif task.difficulty == "Hard":

            if worker.experience >= 5:

                score += 15


        # --------------------------------
        # Skill Match
        # --------------------------------

        for worker_skill in worker.worker_skills:

            skill_name = worker_skill.skill.name.lower()

            if skill_name in task_title:

                score += 10


        # Store worker and score

        recommendations.append(
            {
                "worker": worker,
                "score": score
            }
        )


    # Sort workers by score
    # Highest score first

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )


    # Return top 3 workers

    return recommendations[:3]