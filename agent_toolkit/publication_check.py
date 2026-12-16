"""Lightweight pre-publication checks on the Git index; no secret values printed."""
import re
from pathlib import Path, PurePosixPath
import subprocess

PATTERNS = (
    re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----"),
    re.compile(rb"(?:ghp_|github_pat_|sk-ant-|sk-proj-)[A-Za-z0-9_-]{20,}"),
    re.compile(rb"AIza[A-Za-z0-9_-]{35}"),
)

def restricted_path(name):
    path = PurePosixPath(name)
    lower = path.name.lower()
    return (
        (lower.startswith(".env") and lower != ".env.example")
        or lower in {"credentials.json", "secrets.json"}
        or path.suffix.lower() in {".pem", ".key", ".p12", ".pfx", ".kdbx", ".log"}
        or any(part.lower() in {"private", ".local", ".venv"} for part in path.parts)
    )

def has_secret_pattern(content):
    return any(pattern.search(content) for pattern in PATTERNS)

def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.DEVNULL)

def main():
    root = Path(__file__).resolve().parents[1]
    try:
        if Path(git(root, "rev-parse", "--show-toplevel").decode().strip()).resolve() != root:
            raise ValueError("Not the expected repository root")
        names = git(root, "ls-files", "-z").decode("utf-8").split("\0")
        findings = 0
        skipped = 0
        for name in filter(None, names):
            if restricted_path(name):
                print("Restricted tracked path:", repr(name))
                findings += 1
                continue
            size = int(git(root, "cat-file", "-s", ":" + name))
            if size > 2 * 1024 * 1024:
                print("Manual review required (large file):", repr(name))
                skipped += 1
                continue
            content = git(root, "show", ":" + name)
            if has_secret_pattern(content):
                print("Possible secret pattern in:", repr(name))
                findings += 1
        print(f"Preflight: {findings} finding(s), {skipped} file(s) requiring manual review.")
        return 1 if findings or skipped else 0
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print("Preflight could not complete:", type(exc).__name__)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
