class Poem:
    """Contains a short poem and the lines can be returned to the caller"""

    # '''\      Needded so no newline is introduced in the beginning of the string
    _TEXT = '''\
Deep into that darkness peering,
Long I stood there, wondering, fearing,
Doubting, dreaming dreams no mortals
Ever dared to dream before;
But the silence was unbroken,
And the stillness gave no token,
And the only word there spoken
Was the whispered word, "Lenore!"
This I whispered, and an echo
Murmured back the word, "Lenore!"
Merely this, and nothing more.'''

    def __init__(self) -> None:
        self._lines: list[str] | None = None

    def get_poem(self) -> list[str]:
        """Return a copy of the poem's lines, loading them on first use (Lazy Initialization)"""
        if self._lines is None:
            self._lines = [line.strip() for line in self._TEXT.splitlines()]
        return self._lines.copy()

    def __repr__(self) -> str:
        """Identify the instance allow the develop to know it class should be analyzed."""
        poem = self.get_poem()
        return (
            f"The Poem contains {len(poem)} lines\n"
            f"The first line is {poem[0]}\n"
            f"The last  line is {poem[-1]}"
        )

    def __str__(self) -> str:
        """Create a string representation of the poem.  In this case it prints the poem"""
        return "\n".join(self.get_poem())

    def __len__(self) -> int:
        """The length of the instance of the class is the number of lines in the poem"""
        return len(self.get_poem())
