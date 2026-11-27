"""Validate the staged blobs, including partially staged files and names with spaces."""
import re
import subprocess
import sys


def git(*args):
    return subprocess.check_output(["git", *args])


errors = []
paths = git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z").split(b"\0")
secret = re.compile(r"(?i)\b(?:password|secret|token|api_key)\s*=\s*['\"][^'\"]+['\"]")
for raw in filter(None, paths):
    path = raw.decode("utf-8", "surrogateescape")
    # Course handouts contain deliberate bad examples; they are not application code.
    if re.search(r"(?:^|/)\d{4}_(?:lab|plan)\.md$", path):
        continue
    data = git("show", ":" + path)
    if b"\0" in data:
        continue
    text = data.decode("utf-8-sig", "replace")
    if path.endswith(".py"):
        try:
            compile(text, path, "exec")
        except SyntaxError as exc:
            errors.append(f"{path}:{exc.lineno}: invalid Python syntax")
    if secret.search(text):
        errors.append(f"{path}: potential literal secret; use an environment variable")
    if path.endswith(".md"):
        lines = text.splitlines()
        fenced = False
        for i, line in enumerate(lines):
            if line.lstrip().startswith(("```", "~~~")):
                fenced = not fenced
                continue
            if fenced:
                continue
            if re.match(r"^#{1,6}[^ #]", line):
                errors.append(f"{path}:{i+1}: add a space after heading hashes")
            if re.match(r"^#{1,6} ", line):
                if i and lines[i-1].strip():
                    errors.append(f"{path}:{i+1}: add a blank line before heading")
                if i+1 < len(lines) and lines[i+1].strip():
                    errors.append(f"{path}:{i+1}: add a blank line after heading")
if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print("Staged syntax, secrets and Markdown checks passed")
