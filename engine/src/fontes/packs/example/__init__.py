"""A minimal, fictional jurisdiction pack for documentation and tests.

It recognises citations of the form "Ex. Code 12.345" and resolves them
against a small in-memory set of sections.
"""

from __future__ import annotations

import re
from datetime import UTC, datetime

from fontes.models import Citation, Resolution, SourceDocument, SourceKind, SourceRef

_SECTIONS = {
    "12.345": "A sample statute section used for tests.",
    "12.350": "Another sample statute section used for tests.",
}
_CITE = re.compile(r"Ex\. Code (\d+\.\d+)")


class ExamplePack:
    code = "example"
    name = "Example Jurisdiction"

    def find_sources(self, query: str) -> list[SourceRef]:
        return [
            SourceRef(pack=self.code, kind=SourceKind.STATUTE, id=sec)
            for sec in _SECTIONS
            if query in sec
        ]

    def fetch(self, ref: SourceRef) -> SourceDocument:
        text = _SECTIONS[ref.id]
        return SourceDocument(
            ref=ref,
            title=f"Ex. Code {ref.id}",
            url=f"https://example.invalid/code/{ref.id}",
            text=text,
            paragraphs=[text],
            fetched_at=datetime.now(UTC),
        )

    def extract_citations(self, text: str) -> list[Citation]:
        return [
            Citation(raw=m.group(0), kind=SourceKind.STATUTE, span=m.span())
            for m in _CITE.finditer(text)
        ]

    def resolve(self, citation: Citation) -> Resolution:
        section = citation.raw.removeprefix("Ex. Code ")
        if section in _SECTIONS:
            ref = SourceRef(pack=self.code, kind=SourceKind.STATUTE, id=section)
            return Resolution(citation=citation, found=True, ref=ref)
        return Resolution(citation=citation, found=False, note="Unknown section")
