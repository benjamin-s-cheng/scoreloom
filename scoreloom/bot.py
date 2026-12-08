"""The bot under test.

Edit the snippets, then re-run the cases. The shift-key question is
intentionally missing so the report has a red row.
"""

SNIPPETS = [
    {
        "cues": ("basil", "potted"),
        "answer": "The basil was potted on 2 March 2026. Source tomatoes.md.",
    },
    {
        "cues": ("springs", "corne"),
        "answer": "The Corne uses 25g springs. Source keyboard.md.",
    },
]


def answer(question):
    lowered = (question or "").lower()
    for snippet in SNIPPETS:
        if any(cue in lowered for cue in snippet["cues"]):
            return snippet["answer"]
    return "I don't have that in the bench notes."
