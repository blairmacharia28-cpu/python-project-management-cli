
import argparse

from rich.console import Console
from rich.table import Table

from user import User
from project import Project
from task import Task
from storage import Storage

console = Console()

data = Storage.load_data()


def add_user(args):
    user = User(args.name, args.email)

    data["users"].append(user.to_dict())

    Storage.save_data(data)

    console.print(f"[green]User created: {user}[/green]")


def list_users(args):
    table = Table(title="Registered Users")

    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Email")

    for user in data["users"]:
        table.add_row(
            str(user["user_id"]),
            user["name"],
            user["email"]
        )

    console.print(table)


def add_project(args):
    user = next(
        (u for u in data["users"] if u["user_id"] == args.user_id),
        None
    )

    if user is None:
        console.print("[red]User not found![/red]")
        return

    project_id = max(
        (p["project_id"] for p in data["projects"]),
        default=0
    ) + 1

    project = {
        "project_id": project_id,
        "name": args.name,
        "description": args.description,
        "owner_id": args.user_id,
        "tasks": []
    }

    data["projects"].append(project)
    user["projects"].append(project_id)

    Storage.save_data(data)

    console.print("[green]Project created successfully![/green]")


def list_projects(args):
    table = Table(title="Projects")

    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Owner")
    table.add_column("Description")

    for project in data["projects"]:
        if args.user_id and project["owner_id"] != args.user_id:
            continue

        owner = next(
            (u["name"] for u in data["users"]
             if u["user_id"] == project["owner_id"]),
            "Unknown"
        )

        table.add_row(
            str(project["project_id"]),
            project["name"],
            owner,
            project["description"]
        )

    console.print(table)


def add_task(args):
    project = next(
        (p for p in data["projects"]
         if p["project_id"] == args.project_id),
        None
    )

    if project is None:
        console.print("[red]Project not found![/red]")
        return

    task_id = max(
        (t["task_id"] for t in data["tasks"]),
        default=0
    ) + 1

    task = {
        "task_id": task_id,
        "title": args.title,
        "description": args.description,
        "completed": False,
        "contributors": [],
        "project_id": args.project_id
    }

    data["tasks"].append(task)
    project["tasks"].append(task_id)

    Storage.save_data(data)

    console.print("[green]Task added successfully![/green]")


def complete_task(args):
    task = next(
        (t for t in data["tasks"] if t["task_id"] == args.task_id),
        None
    )

    if task is None:
        console.print("[red]Task not found![/red]")
        return

    task["completed"] = True

    Storage.save_data(data)

    console.print("[green]Task completed![/green]")


def main():
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add user
    add_user_parser = subparsers.add_parser("add-user")
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)
    add_user_parser.set_defaults(func=add_user)

    # List users
    list_users_parser = subparsers.add_parser("list-users")
    list_users_parser.set_defaults(func=list_users)

    # Add project
    add_project_parser = subparsers.add_parser("add-project")
    add_project_parser.add_argument("--name", required=True)
    add_project_parser.add_argument("--description", required=True)
    add_project_parser.add_argument("--user-id", type=int, required=True)
    add_project_parser.set_defaults(func=add_project)

    # List projects
    list_projects_parser = subparsers.add_parser("list-projects")
    list_projects_parser.add_argument("--user-id", type=int)
    list_projects_parser.set_defaults(func=list_projects)

    # Add task
    add_task_parser = subparsers.add_parser("add-task")
    add_task_parser.add_argument("--title", required=True)
    add_task_parser.add_argument("--description", required=True)
    add_task_parser.add_argument("--project-id", type=int, required=True)
    add_task_parser.set_defaults(func=add_task)

    # Complete task
    complete_task_parser = subparsers.add_parser("complete-task")
    complete_task_parser.add_argument("--task-id", type=int, required=True)
    complete_task_parser.set_defaults(func=complete_task)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
