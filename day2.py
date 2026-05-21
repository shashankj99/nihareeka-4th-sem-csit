import json
import os
from datetime import datetime

DATA_FILE = "todos.json"
PRIORITIES = {"1": "High", "2": "Medium", "3": "Low"}

def load_tasks():
    """Load tasks from JSON file. Return empty list if file missing or corrupt."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("  Could not read data file. Starting fresh.")
        return []


def save_tasks(tasks):
    """Persist tasks list to JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(tasks, f, indent=2)
    except IOError as e:
        print(f"  Failed to save: {e}")


def make_task(title, priority="2", category="General"):
    """Create and return a new task dictionary."""
    return {
        "id": int(datetime.now().timestamp() * 1000),
        "title": title,
        "done": False,
        "priority": priority,
        "category": category,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "completed_at": None,
    }


def format_task(task, index):
    """Return a formatted single-line string for a task."""
    status = "✅" if task["done"] else "⬜"
    priority_label = PRIORITIES.get(task["priority"], "Medium")
    done_marker = "\033[9m" if task["done"] else ""  # strikethrough if done
    reset = "\033[0m" if task["done"] else ""
    return (
        f"  [{index:>2}] {status}  {priority_label:<12}  "
        f"{done_marker}{task['title']:<35}{reset}  "
        f"📁 {task['category']}  🕐 {task['created_at']}"
    )


def add_task(tasks):
    """Prompt user and add a new task."""
    print("\n  ── Add New Task ──────────────────────")
    title = input("  Task title: ").strip()
    if not title:
        print("  Title cannot be empty.")
        return
 
    print("  Priority:  1) High   2) Medium   3) Low")
    priority = input("  Choose (1/2/3) [default: 2]: ").strip() or "2"
    if priority not in PRIORITIES:
        priority = "2"
 
    category = input("  Category [default: General]: ").strip() or "General"
 
    task = make_task(title, priority, category)
    tasks.append(task)
    save_tasks(tasks)
    print(f"\n  Task added: \"{title}\"")


def view_tasks(tasks, filter_by=None):
    """Display tasks, optionally filtered by status."""
    print("\n  ── Task List ─────────────────────────")
 
    if filter_by == "pending":
        filtered = [(i, t) for i, t in enumerate(tasks) if not t["done"]]
        print("  Showing: Pending only\n")
    elif filter_by == "done":
        filtered = [(i, t) for i, t in enumerate(tasks) if t["done"]]
        print("  Showing: Completed only\n")
    else:
        filtered = list(enumerate(tasks))
        print("  Showing: All tasks\n")
 
    if not filtered:
        print("  📭 No tasks found.")
        return
 
    # Group by priority
    for priority_key, priority_label in PRIORITIES.items():
        group = [(i, t) for i, t in filtered if t["priority"] == priority_key]
        if group:
            print(f"  {priority_label}")
            print("  " + "-" * 80)
            for i, task in group:
                print(format_task(task, i + 1))
            print()
 
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    print(f"  📊 Progress: {done}/{total} completed", end="")
    if total > 0:
        pct = round(done / total * 100)
        bar = "█" * (pct // 5) + "░" * (20 - pct // 5)
        print(f"  [{bar}] {pct}%")
    else:
        print()
 
 
def complete_task(tasks):
    """Mark a task as done."""
    view_tasks(tasks, filter_by="pending")
    if not any(not t["done"] for t in tasks):
        return
 
    try:
        idx = int(input("  Enter task number to complete: ")) - 1
        if 0 <= idx < len(tasks):
            if tasks[idx]["done"]:
                print("  ℹ️  Task already completed.")
            else:
                tasks[idx]["done"] = True
                tasks[idx]["completed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                save_tasks(tasks)
                print(f"  ✅ Marked done: \"{tasks[idx]['title']}\"")
        else:
            print("  ❌ Invalid task number.")
    except ValueError:
        print("  ❌ Please enter a valid number.")
 
 
def delete_task(tasks):
    """Delete a task by number."""
    view_tasks(tasks)
    if not tasks:
        return
 
    try:
        idx = int(input("  Enter task number to delete: ")) - 1
        if 0 <= idx < len(tasks):
            removed = tasks.pop(idx)
            save_tasks(tasks)
            print(f"  🗑️  Deleted: \"{removed['title']}\"")
        else:
            print("  ❌ Invalid task number.")
    except ValueError:
        print("  ❌ Please enter a valid number.")
 
 
def edit_task(tasks):
    """Edit the title or category of an existing task."""
    view_tasks(tasks)
    if not tasks:
        return
 
    try:
        idx = int(input("  Enter task number to edit: ")) - 1
        if 0 <= idx < len(tasks):
            task = tasks[idx]
            print(f"\n  Editing: \"{task['title']}\"")
            new_title = input(f"  New title [Enter to keep]: ").strip()
            new_cat = input(f"  New category [Enter to keep]: ").strip()
 
            if new_title:
                task["title"] = new_title
            if new_cat:
                task["category"] = new_cat
 
            save_tasks(tasks)
            print("  ✏️  Task updated.")
        else:
            print("  ❌ Invalid task number.")
    except ValueError:
        print("  ❌ Please enter a valid number.")
 
 
def clear_completed(tasks):
    """Remove all completed tasks."""
    before = len(tasks)
    tasks[:] = [t for t in tasks if not t["done"]]
    removed = before - len(tasks)
    if removed:
        save_tasks(tasks)
        print(f"  🧹 Removed {removed} completed task(s).")
    else:
        print("  ℹ️  No completed tasks to remove.")
 
 
def search_tasks(tasks):
    """Search tasks by keyword."""
    query = input("  Search keyword: ").strip().lower()
    if not query:
        return
    results = [(i, t) for i, t in enumerate(tasks) if query in t["title"].lower()]
    print(f"\n  🔍 Results for \"{query}\":\n")
    if results:
        for i, task in results:
            print(format_task(task, i + 1))
    else:
        print("  No tasks matched.")

 
def print_menu():
    print("\n" + "=" * 48)
    print("       📝  TO-DO LIST MANAGER")
    print("=" * 48)
    print("  [1] View all tasks")
    print("  [2] View pending tasks")
    print("  [3] View completed tasks")
    print("  [4] Add a task")
    print("  [5] Complete a task")
    print("  [6] Edit a task")
    print("  [7] Delete a task")
    print("  [8] Search tasks")
    print("  [9] Clear completed tasks")
    print("  [0] Exit")
    print("-" * 48)
 
 
def main():
    tasks = load_tasks()
    print(f"\n  📂 Loaded {len(tasks)} task(s) from {DATA_FILE}")
 
    while True:
        print_menu()
        choice = input("  Choose an option: ").strip()
 
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            view_tasks(tasks, filter_by="pending")
        elif choice == "3":
            view_tasks(tasks, filter_by="done")
        elif choice == "4":
            add_task(tasks)
        elif choice == "5":
            complete_task(tasks)
        elif choice == "6":
            edit_task(tasks)
        elif choice == "7":
            delete_task(tasks)
        elif choice == "8":
            search_tasks(tasks)
        elif choice == "9":
            clear_completed(tasks)
        elif choice == "0":
            print("\n  👋 Goodbye! Your tasks are saved.\n")
            break
        else:
            print("  ⚠️  Invalid option. Please choose 0–9.")
 
 
if __name__ == "__main__":
    main()