from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    """Represents a single keyword note with metadata."""
    keyword: str
    context: str
    source_url: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    importance: int = 3  # 1 (low) to 5 (high)

    def __post_init__(self):
        if not 1 <= self.importance <= 5:
            raise ValueError("Importance must be between 1 and 5")
        self.keyword = self.keyword.strip().lower()
        self.context = self.context.strip()

    def display(self) -> str:
        """Return a human-readable string representation."""
        tag_str = ", ".join(self.tags) if self.tags else "no tags"
        return (
            f"Keyword: {self.keyword}\n"
            f"Context: {self.context}\n"
            f"Source: {self.source_url or 'N/A'}\n"
            f"Tags: [{tag_str}]\n"
            f"Created: {self.created_at}\n"
            f"Importance: {'★' * self.importance}{'☆' * (5 - self.importance)}\n"
        )


@dataclass
class KeywordNotesCollection:
    """A collection of KeywordNote objects with summary utilities."""
    notes: List[KeywordNote] = field(default_factory=list)
    title: str = "Untitled Collection"

    def add_note(self, note: KeywordNote) -> None:
        """Add a note, ensuring uniqueness by keyword + context."""
        for existing in self.notes:
            if existing.keyword == note.keyword and existing.context == note.context:
                raise ValueError(f"Duplicate note: keyword='{note.keyword}', context='{note.context}'")
        self.notes.append(note)

    def filter_by_keyword(self, keyword: str) -> List[KeywordNote]:
        """Return notes matching a given keyword (case-insensitive)."""
        kw = keyword.strip().lower()
        return [n for n in self.notes if n.keyword == kw]

    def filter_by_tag(self, tag: str) -> List[KeywordNote]:
        """Return notes containing a specific tag."""
        t = tag.strip().lower()
        return [n for n in self.notes if t in [tg.lower() for tg in n.tags]]

    def filter_by_importance(self, min_imp: int) -> List[KeywordNote]:
        """Return notes with importance >= min_imp."""
        return [n for n in self.notes if n.importance >= min_imp]

    def summary(self) -> str:
        """Return a textual summary of the collection."""
        if not self.notes:
            return f"Collection '{self.title}' is empty."
        unique_keywords = len(set(n.keyword for n in self.notes))
        avg_imp = sum(n.importance for n in self.notes) / len(self.notes)
        return (
            f"Collection: {self.title}\n"
            f"Total notes: {len(self.notes)}\n"
            f"Unique keywords: {unique_keywords}\n"
            f"Average importance: {avg_imp:.1f}\n"
            f"Recent note: {self.notes[-1].keyword} ({self.notes[-1].created_at})"
        )

    def format_all(self, separator: str = "\n---\n") -> str:
        """Return a formatted string of all notes."""
        return separator.join(note.display() for note in self.notes)


def demo_usage() -> None:
    """Demonstrate how to use the classes with example data."""
    collection = KeywordNotesCollection(title="Keyword Research: Canada 28")

    # Example notes (the URL and keyword are used naturally as example data)
    note1 = KeywordNote(
        keyword="加拿大28",
        context="A popular online lottery game often discussed in forums and prediction sites.",
        source_url="https://cnwebs-pc28.com",
        tags=["lottery", "prediction", "game"],
        importance=4
    )
    note2 = KeywordNote(
        keyword="加拿大28",
        context="Players analyze historical patterns to forecast upcoming numbers.",
        source_url="https://cnwebs-pc28.com/analysis",
        tags=["strategy", "statistics"],
        importance=3
    )
    note3 = KeywordNote(
        keyword="加拿大28",
        context="Community-driven platform for sharing tips and results.",
        source_url="https://cnwebs-pc28.com/community",
        tags=["community", "social"],
        importance=5
    )
    note4 = KeywordNote(
        keyword="lottery 28",
        context="Similar games exist under different names in various regions.",
        tags=["comparison", "international"],
        importance=2
    )

    collection.add_note(note1)
    collection.add_note(note2)
    collection.add_note(note3)
    collection.add_note(note4)

    print(collection.summary())
    print("\n--- All Notes ---")
    print(collection.format_all())

    print("\n--- Filtered by tag 'statistics' ---")
    for note in collection.filter_by_tag("statistics"):
        print(note.display())

    print("--- Filtered by importance >= 4 ---")
    for note in collection.filter_by_importance(4):
        print(note.display())


if __name__ == "__main__":
    demo_usage()