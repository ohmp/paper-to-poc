import collections
def solve(payload):
    if not isinstance(payload, dict):
        raise ValueError("payload must be a dictionary.")
    required_keys = {"tasks", "min_skills", "min_tasks"}
    if set(payload.keys()) != required_keys:
        raise ValueError("payload must contain exactly the keys: tasks, min_skills, min_tasks.")
    tasks = payload.get("tasks")
    min_skills = payload.get("min_skills")
    min_tasks = payload.get("min_tasks")
    if not isinstance(tasks, list) or not tasks:
        raise ValueError("tasks must be a non-empty list.")
    if not isinstance(min_skills, int) or min_skills <= 0:
        raise ValueError("min_skills must be a positive integer.")
    if not isinstance(min_tasks, int) or min_tasks <= 0:
        raise ValueError("min_tasks must be a positive integer.")
    all_skills = set()
    task_count = 0
    for task in tasks:
        if not isinstance(task, dict):
            raise ValueError("Each item in tasks must be a dictionary.")
        if not all(key in task for key in ["task_id", "skills"]):
            raise ValueError("Each task dictionary must contain 'task_id' and 'skills' keys.")
        task_id = task.get("task_id")
        skills = task.get("skills")
        if not isinstance(task_id, str) or not task_id:
            raise ValueError("task_id must be a non-empty string.")
        if not isinstance(skills, list) or not skills:
            raise ValueError("skills must be a non-empty list.")
        for skill in skills:
            if not isinstance(skill, str) or not skill:
                raise ValueError("Each skill must be a non-empty string.")
            all_skills.add(skill)
        task_count += 1
    skill_count = len(all_skills)
    eligible = skill_count >= min_skills and task_count >= min_tasks
    sorted_skills = sorted(list(all_skills))
    return {
        "eligible": eligible,
        "skill_count": skill_count,
        "skills": sorted_skills
    }
