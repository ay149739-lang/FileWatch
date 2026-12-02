import hashlib
import os

import filewatch


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def setup(tmp_path, files):
    folder = tmp_path / "data"
    for name, text in files.items():
        write(folder / name, text)
    base = str(tmp_path / "baseline.json")
    return str(folder), base


def test_hash_file(tmp_path):
    f = tmp_path / "a.txt"
    f.write_text("hello")
    assert filewatch.hash_file(str(f)) == hashlib.sha256(b"hello").hexdigest()


def test_snapshot_includes_subfolders(tmp_path):
    folder, base = setup(tmp_path, {"a.txt": "top", "sub/b.txt": "data"})
    snap = filewatch.snapshot(folder)
    assert "a.txt" in snap
    assert os.path.join("sub", "b.txt") in snap


def test_check_no_changes(tmp_path, capsys):
    folder, base = setup(tmp_path, {"a.txt": "one"})
    filewatch.save_baseline(folder, base)
    filewatch.check(folder, base)
    assert "No changes detected." in capsys.readouterr().out


def test_check_finds_modified(tmp_path, capsys):
    folder, base = setup(tmp_path, {"a.txt": "one"})
    filewatch.save_baseline(folder, base)
    write(tmp_path / "data" / "a.txt", "two")
    filewatch.check(folder, base)
    out = capsys.readouterr().out
    assert "Modified:" in out
    assert "a.txt" in out


def test_check_finds_added(tmp_path, capsys):
    folder, base = setup(tmp_path, {"a.txt": "one"})
    filewatch.save_baseline(folder, base)
    write(tmp_path / "data" / "b.txt", "new file")
    filewatch.check(folder, base)
    out = capsys.readouterr().out
    assert "Added:" in out
    assert "b.txt" in out


def test_check_finds_deleted(tmp_path, capsys):
    folder, base = setup(tmp_path, {"a.txt": "one", "b.txt": "gone soon"})
    filewatch.save_baseline(folder, base)
    os.remove(tmp_path / "data" / "b.txt")
    filewatch.check(folder, base)
    out = capsys.readouterr().out
    assert "Deleted:" in out
    assert "b.txt" in out
