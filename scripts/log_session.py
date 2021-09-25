"""Append a quick session note to the diary."""

from datetime import datetime


def log_session(note: str, path: str = "docs/notes.md"):
    stamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M")
    with open(path, "a") as log_file:
        log_file.write(f"- {stamp}: {note}\n")


if __name__ == "__main__":
    log_session("Refreshed AuroraDeck during a quiet afternoon.")
