import argparse

from utils.storage import load_data, save_data


def add_user(args):
    data = load_data()

    user = {
        "name": args.name,
        "email": args.email,
        "projects": []
    }

    data["users"].append(user)

    save_data(data)

    print(f"User {args.name} added successfully.")


def list_users(args):
    data = load_data()

    for user in data["users"]:
        print(
            f"Name: {user['name']} | "
            f"Email: {user['email']}"
        )


def add_project(args):
    data = load_data()

    for user in data["users"]:
        if user["name"] == args.user:

            project = {
                "title": args.title,
                "description": args.description,
                "due_date": args.due_date,
                "tasks": []
            }

            user["projects"].append(project)

            save_data(data)

            print("Project added.")
            return

    print("User not found.")


def add_task(args):
    data = load_data()

    for user in data["users"]:
        for project in user["projects"]:

            if project["title"] == args.project:

                task = {
                    "title": args.title,
                    "status": "Pending",
                    "assigned_to": args.assigned_to
                }

                project["tasks"].append(task)

                save_data(data)

                print("Task added.")
                return

    print("Project not found.")


def complete_task(args):
    data = load_data()

    for user in data["users"]:
        for project in user["projects"]:
            for task in project["tasks"]:

                if task["title"] == args.title:
                    task["status"] = "Completed"

                    save_data(data)

                    print("Task completed.")
                    return

    print("Task not found.")


parser = argparse.ArgumentParser()

subparsers = parser.add_subparsers()


# ADD USER
user_parser = subparsers.add_parser("add-user")
user_parser.add_argument("--name", required=True)
user_parser.add_argument("--email", required=True)
user_parser.set_defaults(func=add_user)


# LIST USERS
list_parser = subparsers.add_parser("list-users")
list_parser.set_defaults(func=list_users)


# ADD PROJECT
project_parser = subparsers.add_parser("add-project")
project_parser.add_argument("--user", required=True)
project_parser.add_argument("--title", required=True)
project_parser.add_argument("--description", required=True)
project_parser.add_argument("--due_date", required=True)
project_parser.set_defaults(func=add_project)


# ADD TASK
task_parser = subparsers.add_parser("add-task")
task_parser.add_argument("--project", required=True)
task_parser.add_argument("--title", required=True)
task_parser.add_argument("--assigned_to")
task_parser.set_defaults(func=add_task)


# COMPLETE TASK
complete_parser = subparsers.add_parser("complete-task")
complete_parser.add_argument("--title", required=True)
complete_parser.set_defaults(func=complete_task)


if __name__ == "__main__":
    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()