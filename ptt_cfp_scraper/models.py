from dataclasses import dataclass, field


@dataclass
class Comment:
    tag: str          # '推', '噓', '→'
    author: str
    content: str
    date_str: str | None


@dataclass
class Article:
    id: str
    board: str
    title: str
    category: str | None
    author: str
    date: str
    content: str
    url: str
    comments: list[Comment] = field(default_factory=list)
