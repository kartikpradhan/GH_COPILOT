import os
import shutil
import pytest
from backup_db import backup_database, restore_database, active_db_file, backup_db_file

@pytest.fixture(autouse=True)
def setup_and_teardown(tmp_path, monkeypatch):
    # Setup: create dummy db files in temp dir and patch their paths
    active = tmp_path / "active.db"
    backup = tmp_path / "backup.db"
    active.write_text("active content")
    backup.write_text("backup content")

    monkeypatch.setattr("backup_db.active_db_file", str(active))
    monkeypatch.setattr("backup_db.backup_db_file", str(backup))

    yield

    # Teardown: remove files
    for f in [active, backup]:
        if f.exists():
            f.unlink()

def test_backup_database_overwrites_backup(monkeypatch, tmp_path):
    active = tmp_path / "active.db"
    backup = tmp_path / "backup.db"
    active.write_text("new active data")
    backup.write_text("old backup data")

    monkeypatch.setattr("backup_db.active_db_file", str(active))
    monkeypatch.setattr("backup_db.backup_db_file", str(backup))

    backup_database()
    assert backup.read_text() == "new active data"

def test_restore_database_overwrites_active(monkeypatch, tmp_path):
    active = tmp_path / "active.db"
    backup = tmp_path / "backup.db"
    active.write_text("old active data")
    backup.write_text("backup data")

    monkeypatch.setattr("backup_db.active_db_file", str(active))
    monkeypatch.setattr("backup_db.backup_db_file", str(backup))

    restore_database()
    assert active.read_text() == "backup data"

def test_backup_database_missing_active(monkeypatch, tmp_path, caplog):
    active = tmp_path / "active.db"
    backup = tmp_path / "backup.db"
    backup.write_text("backup data")
    monkeypatch.setattr("backup_db.active_db_file", str(active))
    monkeypatch.setattr("backup_db.backup_db_file", str(backup))
    if active.exists():
        active.unlink()

    with caplog.at_level("ERROR"):
        backup_database()
        assert "Backup failed" in caplog.text

def test_restore_database_missing_backup(monkeypatch, tmp_path, caplog):
    active = tmp_path / "active.db"
    backup = tmp_path / "backup.db"
    active.write_text("active data")
    monkeypatch.setattr("backup_db.active_db_file", str(active))
    monkeypatch.setattr("backup_db.backup_db_file", str(backup))
    if backup.exists():
        backup.unlink()

    with caplog.at_level("ERROR"):
        restore_database()
        assert "Restore failed" in caplog.text