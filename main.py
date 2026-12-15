
import argparse

from lib.task_manager import TaskManager


manager = TaskManager()


def main():
    parser = argparse.ArgumentParser(
        description="Task Management CLI"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add task command
    add_parser = subparsers.add_parser(
        "add-task",
        help="Add a new task"
    )
    add_parser.add_argument("--user", required=True)
    add_parser.add_argument("--title", required=True)

    # Complete task command
    complete_parser = subparsers.add_parser(
        "complete-task",
        help="Mark a task as complete"
    )
    complete_parser.add_argument("--user", required=True)
    complete_parser.add_argument("--task-id", type=int, required=True)

    # List tasks command
    list_parser = subparsers.add_parser(
        "list-tasks",
        help="Display all tasks belonging to a user"
    )
    list_parser.add_argument("--user", required=True)

    args = parser.parse_args()

    if args.command == "add-task":
        task = manager.add_task(args.user, args.title)

        print(f"Task added successfully for {args.user}!")
        print(f"Task ID: {task['id']}")

    elif args.command == "complete-task":
        success = manager.complete_task(
            args.user,
            args.task_id
        )

        if success:
            print(f"Task {args.task_id} marked as complete!")
        else:
            print("Task not found for this user.")

    elif args.command == "list-tasks":
        user_tasks = manager.list_tasks(args.user)

        if user_tasks:
            for task in user_tasks:
                status = "Completed" if task["completed"] else "Pending"

                print(
                    f"ID: {task['id']} | "
                    f"{task['title']} | {status}"
                )
        else:
            print("No tasks found for this user.")


if __name__ == "__main__":
    main()
