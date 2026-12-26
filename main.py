"""Build a static import inventory for Python source."""
import ast
import sys


def analyze(text):
    try:
        tree = ast.parse(text)
    except SyntaxError as error:
        raise ValueError(f"Line {error.lineno}: {error.msg}") from error
    groups = dict(standard={}, candidates={}, relative={})
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = ["." * node.level + (node.module or "")]
        else:
            continue
        for name in names:
            if name.startswith("."):
                group = "relative"
            else:
                name = name.split(".")[0]
                group = "standard" if name in sys.stdlib_module_names else "candidates"
            groups[group].setdefault(name, set()).add(node.lineno)
    return {group: {k: sorted(v) for k, v in sorted(items.items())}
            for group, items in groups.items()}

    
if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 input")
    args = parser.parse_args()
    try:
        report = analyze(args.file.read_text(encoding="utf-8-sig"))
        print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, ArithmeticError, KeyError, TypeError) as error:
        parser.error(str(error))
