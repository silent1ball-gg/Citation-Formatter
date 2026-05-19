import re
from .models import Paper

AUTHOR_FORMATS = {
    "last_first": lambda a: f"{a.family}, {a.given}",
    "last_first_space": lambda a: f"{a.family} {a.given}",
    "first_last": lambda a: f"{a.given} {a.family}",
    "last_only": lambda a: a.family,
    "initials_last": lambda a: f"{a.given[0]}. {a.family}" if a.given else a.family,
}


def _format_authors(authors: list, fmt: str, max_n: int | None) -> str:
    formatter = AUTHOR_FORMATS.get(fmt, AUTHOR_FORMATS["last_first"])
    formatted = [formatter(a) for a in authors if a.family]
    if not formatted:
        return ""
    if max_n is not None and 0 < max_n < len(formatted):
        return ", ".join(formatted[:max_n])
    return ", ".join(formatted)


def format_citation(paper: Paper, template: str, author_fmt: str = "last_first") -> str:
    result = template

    def sub_authors(m: re.Match) -> str:
        n = int(m.group(1)) if m.group(1) else None
        return _format_authors(paper.authors, author_fmt, n)

    result = re.sub(r"\{authors(?::(\d+))?\}", sub_authors, result)

    for key in ["year", "title", "journal", "volume", "issue", "pages", "doi"]:
        result = result.replace(f"{{{key}}}", getattr(paper, key) or "")

    result = re.sub(r" {2,}", " ", result)
    return result.strip()
