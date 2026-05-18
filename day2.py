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