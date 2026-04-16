from __future__ import annotations


def safe_load(text: str) -> dict:
    """Simple YAML loader for this project config style (dict/list/scalar)."""
    root: dict = {}
    stack = [(0, root)]

    for raw in text.splitlines():
        line = raw.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue

        indent = len(line) - len(line.lstrip(" "))
        line = line.strip()

        while stack and indent < stack[-1][0]:
            stack.pop()

        container = stack[-1][1]

        if line.startswith("- "):
            item = line[2:].strip()
            if isinstance(container, list):
                container.append(_parse_scalar(item))
            continue

        if ":" in line:
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()

            if val == "":
                # decide next container by peeking current style
                next_container = {}
                if isinstance(container, dict):
                    container[key] = next_container
                    stack.append((indent + 2, next_container))
            else:
                if isinstance(container, dict):
                    container[key] = _parse_scalar(val)

        # convert dict placeholders to list if first child is '-'
        if isinstance(container, dict):
            for k, v in list(container.items()):
                if isinstance(v, dict) and not v:
                    # leave as dict; higher-level keys are dict in this project
                    pass

    # second pass to transform leaf dict-with-numbered keys? not needed.
    return _normalize_lists(root)


def _parse_scalar(value: str):
    if value.lower() in {"true", "false"}:
        return value.lower() == "true"
    try:
        return int(value)
    except ValueError:
        return value


def _normalize_lists(data):
    if isinstance(data, dict):
        out = {}
        for k, v in data.items():
            out[k] = _normalize_lists(v)
        return out
    if isinstance(data, list):
        return [_normalize_lists(v) for v in data]
    return data
