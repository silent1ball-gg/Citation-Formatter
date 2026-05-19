from dataclasses import dataclass, field


@dataclass
class Author:
    given: str
    family: str


@dataclass
class Paper:
    title: str = ""
    authors: list[Author] = field(default_factory=list)
    journal: str = ""
    year: str = ""
    volume: str | None = None
    issue: str | None = None
    pages: str | None = None
    doi: str | None = None
    url: str | None = None
