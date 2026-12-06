import argparse
import os
from pathlib import Path
import subprocess


IGNORE_RULES = (b".skills-thing/", b"SKILLS-THING.md", b"SKILLS_THING.md")


def global_ignore_path(project_root: Path) -> Path:
    config = subprocess.run(
        ["git", "config", "--global", "--includes", "--path", "--get", "core.excludesFile"],
        capture_output=True,
        cwd=project_root,
    )
    if config.returncode == 0:
        path = Path(os.fsdecode(config.stdout.rstrip(b"\r\n")))
        if not path.is_absolute():
            raise ValueError("Set global core.excludesFile to an absolute or ~/ path.")
        return path
    if config.returncode != 1 or config.stderr:
        raise ValueError(os.fsdecode(config.stderr).strip() or "Could not read Git config.")

    xdg_config = os.environ.get("XDG_CONFIG_HOME")
    if xdg_config:
        return Path(xdg_config) / "git" / "ignore"
    home = Path(os.environ["HOME"]) if os.environ.get("HOME") else Path.home()
    return home / ".config" / "git" / "ignore"


def add_ignore_rules(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+b") as ignore:
        ignore.seek(0)
        existing = ignore.read().removeprefix(b"\xef\xbb\xbf")
        missing = [rule for rule in IGNORE_RULES if rule not in existing.splitlines()]
        if missing:
            newline = b"\r\n" if b"\r\n" in existing else b"\n"
            separator = newline if existing and not existing.endswith(b"\n") else b""
            ignore.write(separator + newline.join(missing) + newline)


def main() -> None:
    parser = argparse.ArgumentParser(description="Set up the local skills-thing directory and Git ignore rules.")
    parser.add_argument("project_root", type=Path)
    args = parser.parse_args()
    project_root = args.project_root.resolve()
    if not project_root.is_dir():
        parser.error(f"Project root is not a directory: {project_root}")

    try:
        ignore_path = global_ignore_path(project_root)
        local_dir = project_root / ".skills-thing"
        local_dir.mkdir(exist_ok=True)
        add_ignore_rules(ignore_path)
    except (OSError, ValueError) as error:
        parser.exit(1, f"skills-thing setup: {error}\n")

    print(f"Local directory: {local_dir}")
    print(f"Global Git ignore: {ignore_path}")


if __name__ == "__main__":
    main()
