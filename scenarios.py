import json
from pathlib import Path

DEFAULTS = {
    "PPT": {
        "template": "{authors:1}, et al. {journal} {volume}.{issue} ({year}): {pages}.",
        "author_format": "last_first_space",
    },
    "论文": {
        "template": "{authors} ({year}). {title}. {journal}, {volume}({issue}), {pages}.",
        "author_format": "last_first",
    },
    "简洁": {
        "template": "{authors:1} ({year}). {title}.",
        "author_format": "last_only",
    },
    "海报": {
        "template": "{authors:3}, et al. {journal} ({year}).",
        "author_format": "last_first_space",
    },
}

FORMAT_OPTIONS = ["last_first", "last_first_space", "first_last", "last_only", "initials_last"]
FORMAT_LABELS = {
    "last_first": "Sun, Kewei",
    "last_first_space": "Sun Kewei",
    "first_last": "Kewei Sun",
    "last_only": "Sun",
    "initials_last": "K. Sun",
}


def _path() -> Path:
    p = Path.home() / ".citation_formatter" / "scenarios.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


def load() -> dict:
    path = _path()
    if path.exists():
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            pass
    save(DEFAULTS)
    return dict(DEFAULTS)


def save(scenarios: dict) -> None:
    with open(_path(), "w", encoding="utf-8") as f:
        json.dump(scenarios, f, ensure_ascii=False, indent=2)


def get(name: str) -> dict | None:
    return load().get(name)


def add(name: str, template: str, author_format: str) -> None:
    scenarios = load()
    scenarios[name] = {"template": template, "author_format": author_format}
    save(scenarios)


def delete(name: str) -> bool:
    scenarios = load()
    if name not in scenarios:
        return False
    del scenarios[name]
    save(scenarios)
    return True
