import argparse
from rich.console import Console
from rich.table import Table
from models.entities import User
from utils.storage import load_users, save_users

console = Console()


def find_user(users: list[User], name: str):
    for user in users:
        if user.name.lower() == name.lower():
            return user
    return None


def find_project(users: list[User], title: str):
    for user in users:
        project = user.get_project(title)
        if project:
            return user, project
    return None, None


def cmd_add_user(args):
    users = load_users()
    if find_user(users, args.name):
        console.print(f"[yellow]User '{args.name}' already exists.[/yellow]")
        return
    next_id = max((u.id for u in users), default=0) + 1
    users.append(User(next_id, args.name))
    save_users(users)
    console.print(f"[green]Added user:[/green] {args.name}")


def cmd_list_users(_args):
    users = load_users()
    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return
    table = Table(title="Users")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="bold")
    table.add_column("Projects", style="magenta")
    for u in users:
        table.add_row(str(u.id), u.name, str(len(u.projects)))
    console.print(table)


def cmd_add_project(args):
    users = load_users()
    user = find_user(users, args.user)
    if not user:
        console.print(f"[red]User '{args.user}' not found.[/red]")
        return
    if user.get_project(args.title):
        console.print(f"[yellow]Project '{args.title}' already exists for {user.name}.[/yellow]")
        return
    user.add_project(args.title)
    save_users(users)
    console.print(f"[green]Added project '{args.title}' to {user.name}.[/green]")


def cmd_list_projects(args):
    users = load_users()
    if args.user:
        user = find_user(users, args.user)
        if not user:
            console.print(f"[red]User '{args.user}' not found.[/red]")
            return
        users = [user]

    table = Table(title="Projects & Tasks")
    table.add_column("User", style="cyan")
    table.add_column("Project", style="bold")
    table.add_column("Tasks", style="white")
    found = False
    for u in users:
        for p in u.projects:
            found = True
            task_list = ", ".join(
                f"{'[x]' if t.completed else '[ ]'} {t.title}" for t in p.tasks
            ) or "No tasks"
            table.add_row(u.name, p.title, task_list)
    if not found:
        console.print("[yellow]No projects found.[/yellow]")
        return
    console.print(table)


def cmd_add_task(args):
    users = load_users()
    user, project = find_project(users, args.project)
    if not project:
        console.print(f"[red]Project '{args.project}' not found.[/red]")
        return
    if project.get_task(args.title):
        console.print(f"[yellow]Task '{args.title}' already exists in '{project.title}'.[/yellow]")
        return
    project.add_task(args.title)
    save_users(users)
    console.print(f"[green]Added task '{args.title}' to project '{project.title}' ({user.name}).[/green]")


def cmd_complete_task(args):
    users = load_users()
    _, project = find_project(users, args.project)
    if not project:
        console.print(f"[red]Project '{args.project}' not found.[/red]")
        return
    task = project.get_task(args.title)
    if not task:
        console.print(f"[red]Task '{args.title}' not found in '{project.title}'.[/red]")
        return
    task.mark_complete()
    save_users(users)
    console.print(f"[green]Completed task '{task.title}' in '{project.title}'.[/green]")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Dev Team Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_add_user = subparsers.add_parser("add-user", help="Add a new user")
    p_add_user.add_argument("--name", required=True, help="User's name")
    p_add_user.set_defaults(func=cmd_add_user)

    p_list_users = subparsers.add_parser("list-users", help="List all users")
    p_list_users.set_defaults(func=cmd_list_users)

    p_add_proj = subparsers.add_parser("add-project", help="Add a project to a user")
    p_add_proj.add_argument("--user", required=True, help="Owner's name")
    p_add_proj.add_argument("--title", required=True, help="Project title")
    p_add_proj.set_defaults(func=cmd_add_project)

    p_list_proj = subparsers.add_parser("list-projects", help="List projects and tasks")
    p_list_proj.add_argument("--user", help="Filter by user name")
    p_list_proj.set_defaults(func=cmd_list_projects)

    p_add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    p_add_task.add_argument("--project", required=True, help="Project title")
    p_add_task.add_argument("--title", required=True, help="Task title")
    p_add_task.set_defaults(func=cmd_add_task)

    p_done = subparsers.add_parser("complete-task", help="Mark a task as complete")
    p_done.add_argument("--project", required=True, help="Project title")
    p_done.add_argument("--title", required=True, help="Task title")
    p_done.set_defaults(func=cmd_complete_task)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.func(args)
    except ValueError as err:
        console.print(f"[red]Error:[/red] {err}")


if __name__ == "__main__":
    main()
