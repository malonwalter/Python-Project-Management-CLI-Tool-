from models.project import Project
from models.task import Task


def test_add_task():
    project = Project(
        "CLI Tool",
        "Project Description",
        "2026-12-31"
    )

    task = Task("Build CLI")

    project.add_task(task)

    assert len(project.tasks) == 1