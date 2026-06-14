from models.user import User
from models.project import Project


def test_add_project():
    user = User(
        "Alex",
        "alex@email.com"
    )

    project = Project(
        "CLI Tool",
        "Description",
        "2026-12-31"
    )

    user.add_project(project)

    assert len(user.projects) == 1