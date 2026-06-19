import os
import tempfile
from datetime import datetime, timedelta

import pytest

from todo import (
    DATA_FILE,
    Task,
    adauga,
    gata,
    sterge,
    listeaza,
    parse_command,
    load_tasks,
    save_tasks,
)


@pytest.fixture(autouse=True)
def temp_data_file(monkeypatch):
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".json", mode="w")
    tmp.close()
    monkeypatch.setattr("todo.DATA_FILE", tmp.name)
    yield tmp.name
    if os.path.exists(tmp.name):
        os.unlink(tmp.name)


def make_task(id, titlu="test", status="in_lucru", data_creare=None):
    if data_creare is None:
        data_creare = datetime.now()
    return Task(id=id, titlu=titlu, status=status, data_creare=data_creare)


class TestTask:
    def test_to_dict_and_from_dict(self):
        now = datetime.now()
        t = Task(id=1, titlu="foo", status="in_lucru", data_creare=now)
        d = t.to_dict()
        assert d["id"] == 1
        assert d["titlu"] == "foo"
        assert d["status"] == "in_lucru"
        assert d["data_creare"] == now.isoformat()

        t2 = Task.from_dict(d)
        assert t2.id == 1
        assert t2.titlu == "foo"
        assert t2.status == "in_lucru"
        assert t2.data_creare == now


class TestAdauga:
    def test_adauga_single(self):
        tasks = []
        adauga(tasks, "task1")
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].titlu == "task1"
        assert tasks[0].status == "in_lucru"
        assert isinstance(tasks[0].data_creare, datetime)

    def test_adauga_auto_increment(self):
        tasks = [make_task(id=1)]
        adauga(tasks, "task2")
        assert tasks[1].id == 2

    def test_adauga_persists(self):
        tasks = []
        adauga(tasks, "persist")
        loaded = load_tasks()
        assert len(loaded) == 1
        assert loaded[0].titlu == "persist"


class TestGata:
    def test_gata_marks_resolved(self):
        tasks = [make_task(id=1, titlu="doit")]
        gata(tasks, 1)
        assert tasks[0].status == "rezolvat"

    def test_gata_invalid_id(self, capsys):
        tasks = [make_task(id=1)]
        gata(tasks, 99)
        captured = capsys.readouterr()
        assert "Nu există nicio sarcină cu ID-ul specificat" in captured.out

    def test_gata_persists(self):
        tasks = [make_task(id=1)]
        gata(tasks, 1)
        loaded = load_tasks()
        assert loaded[0].status == "rezolvat"


class TestSterge:
    def test_sterge_removes_task(self):
        tasks = [make_task(id=1), make_task(id=2)]
        sterge(tasks, 1)
        assert len(tasks) == 1
        assert tasks[0].id == 2

    def test_sterge_invalid_id(self, capsys):
        tasks = [make_task(id=1)]
        sterge(tasks, 99)
        captured = capsys.readouterr()
        assert "Nu există nicio sarcină cu ID-ul specificat" in captured.out

    def test_sterge_persists(self):
        tasks = [make_task(id=1)]
        sterge(tasks, 1)
        loaded = load_tasks()
        assert len(loaded) == 0


class TestListeaza:
    def test_listeaza_empty(self, capsys):
        listeaza([])
        captured = capsys.readouterr()
        assert "Nu există sarcini" in captured.out

    def test_listeaza_shows_all_ordered(self, capsys):
        tasks = [make_task(id=2, titlu="b"), make_task(id=1, titlu="a")]
        listeaza(tasks)
        captured = capsys.readouterr()
        assert "a" in captured.out
        assert "b" in captured.out

    def test_listeaza_filtreaza_zile(self, capsys):
        vechi = make_task(id=1, titlu="vechi", data_creare=datetime.now() - timedelta(days=10))
        nou = make_task(id=2, titlu="nou", data_creare=datetime.now())
        listeaza([vechi, nou], zile=3)
        captured = capsys.readouterr()
        assert "vechi" not in captured.out
        assert "nou" in captured.out

    def test_listeaza_empty_filter(self, capsys):
        vechi = make_task(id=1, titlu="vechi", data_creare=datetime.now() - timedelta(days=10))
        listeaza([vechi], zile=3)
        captured = capsys.readouterr()
        assert "Nu există sarcini în perioada specificată" in captured.out


class TestParseCommand:
    def test_adauga(self):
        assert parse_command("adauga cumpara paine") == ("adauga", "cumpara paine")
        assert parse_command("adauga")[0] == "invalid"

    def test_gata(self):
        assert parse_command("gata 5") == ("gata", 5)
        assert parse_command("gata abc")[0] == "invalid"
        assert parse_command("gata 1 2")[0] == "invalid"

    def test_sterge(self):
        assert parse_command("sterge 3") == ("sterge", 3)
        assert parse_command("sterge abc")[0] == "invalid"
        assert parse_command("sterge 1 2")[0] == "invalid"

    def test_listeaza(self):
        assert parse_command("listeaza") == ("listeaza", None)
        assert parse_command("listeaza --zile 7") == ("listeaza", 7)
        assert parse_command("listeaza --zile abc")[0] == "invalid"
        assert parse_command("listeaza extra")[0] == "invalid"

    def test_iesire(self):
        assert parse_command("iesire") == ("iesire", None)

    def test_invalid(self):
        assert parse_command("") == (None, None)
        assert parse_command("comanda_necunoscuta")[0] == "invalid"

    def test_case_insensitive(self):
        assert parse_command("ADAUGA test") == ("adauga", "test")
        assert parse_command("IESIRE") == ("iesire", None)


class TestSaveLoad:
    def test_save_and_load(self):
        now = datetime(2024, 6, 1, 12, 0, 0)
        tasks = [make_task(id=1, titlu="salvat", data_creare=now)]
        save_tasks(tasks)
        loaded = load_tasks()
        assert len(loaded) == 1
        assert loaded[0].titlu == "salvat"
        assert loaded[0].data_creare == now

    def test_load_nonexistent(self, temp_data_file):
        os.unlink(temp_data_file)
        tasks = load_tasks()
        assert tasks == []
