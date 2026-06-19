import json
import os
from datetime import datetime, timedelta

DATA_FILE = "todo.json"


class Task:
    def __init__(self, id, titlu, status, data_creare):
        self.id = id
        self.titlu = titlu
        self.status = status
        self.data_creare = data_creare

    def to_dict(self):
        return {
            "id": self.id,
            "titlu": self.titlu,
            "status": self.status,
            "data_creare": self.data_creare.isoformat(),
        }

    @classmethod
    def from_dict(cls, d):
        return cls(
            id=d["id"],
            titlu=d["titlu"],
            status=d["status"],
            data_creare=datetime.fromisoformat(d["data_creare"]),
        )

    def __repr__(self):
        return f"{self.id}. {self.titlu} [{self.status}] (creat: {self.data_creare.strftime('%Y-%m-%d %H:%M')})"


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [Task.from_dict(item) for item in data]


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([t.to_dict() for t in tasks], f, indent=2, ensure_ascii=False)


def next_id(tasks):
    return max((t.id for t in tasks), default=0) + 1


def adauga(tasks, titlu):
    task = Task(
        id=next_id(tasks),
        titlu=titlu,
        status="in_lucru",
        data_creare=datetime.now(),
    )
    tasks.append(task)
    save_tasks(tasks)
    print(f"Sarcina „{titlu}” a fost adăugată cu ID-ul {task.id}.")


def gata(tasks, task_id):
    for t in tasks:
        if t.id == task_id:
            t.status = "rezolvat"
            save_tasks(tasks)
            print(f"Sarcina „{t.titlu}” a fost marcată ca rezolvată.")
            return
    print("Eroare: Nu există nicio sarcină cu ID-ul specificat.")


def sterge(tasks, task_id):
    for i, t in enumerate(tasks):
        if t.id == task_id:
            stears = tasks.pop(i)
            save_tasks(tasks)
            print(f"Sarcina „{stears.titlu}” a fost ștearsă.")
            return
    print("Eroare: Nu există nicio sarcină cu ID-ul specificat.")


def listeaza(tasks, zile=None):
    if not tasks:
        print("Nu există sarcini.")
        return

    sortate = sorted(tasks, key=lambda t: t.id)
    if zile is not None:
        limita = datetime.now() - timedelta(days=zile)
        sortate = [t for t in sortate if t.data_creare >= limita]

    if not sortate:
        print("Nu există sarcini în perioada specificată.")
        return

    print(f"{'ID':<4} {'Titlu':<30} {'Status':<10} {'Data creării'}")
    print("-" * 60)
    for t in sortate:
        print(
            f"{t.id:<4} {t.titlu:<30} {t.status:<10} {t.data_creare.strftime('%Y-%m-%d %H:%M')}"
        )


def parse_command(line):
    parts = line.strip().split()
    if not parts:
        return None, None
    cmd = parts[0].lower()
    args = parts[1:]

    if cmd == "iesire":
        return "iesire", None
    if cmd == "listeaza":
        if args and args[0] == "--zile" and len(args) == 2:
            try:
                return "listeaza", int(args[1])
            except ValueError:
                return "invalid", None
        elif args:
            return "invalid", None
        return "listeaza", None
    if cmd == "adauga":
        if not args:
            return "invalid", None
        return "adauga", " ".join(args)
    if cmd == "gata":
        if len(args) != 1:
            return "invalid", None
        try:
            return "gata", int(args[0])
        except ValueError:
            return "invalid", None
    if cmd == "sterge":
        if len(args) != 1:
            return "invalid", None
        try:
            return "sterge", int(args[0])
        except ValueError:
            return "invalid", None
    return "invalid", None


def main():
    tasks = load_tasks()
    print("Aplicație TODO List. Tastează 'listeaza' pentru a vedea sarcinile sau 'iesire' pentru a închide.")

    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nLa revedere!")
            break

        if not line:
            continue

        cmd, arg = parse_command(line)

        if cmd == "iesire":
            print("La revedere!")
            break
        elif cmd == "adauga":
            adauga(tasks, arg)
        elif cmd == "gata":
            gata(tasks, arg)
        elif cmd == "sterge":
            sterge(tasks, arg)
        elif cmd == "listeaza":
            listeaza(tasks, arg)
        else:
            print("Comandă invalidă. Tastează 'listeaza' pentru a vedea sarcinile sau 'iesire' pentru a închide.")


if __name__ == "__main__":
    main()
