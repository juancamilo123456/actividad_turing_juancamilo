from dataclasses import dataclass, field

@dataclass
class Tape:
    blank: str = "_"
    cells: dict = field(default_factory=dict)  # position -> symbol
    head: int = 0

    @classmethod
    def from_input(cls, input_string: str, blank: str = "_"):
        t = cls(blank=blank)
        for i, ch in enumerate(input_string):
            t.cells[i] = ch
        t.head = 0
        return t

    def read(self) -> str:
        return self.cells.get(self.head, self.blank)

    def write(self, symbol: str) -> None:
        if symbol == self.blank and self.head in self.cells:
            # optional: avoid growing dict with blanks
            del self.cells[self.head]
        else:
            self.cells[self.head] = symbol

    def move_left(self) -> None:
        self.head -= 1

    def move_right(self) -> None:
        self.head += 1

    def to_string(self, window: int = 20) -> str:
        # Render a small window around the head for logging
        positions = list(self.cells.keys()) or [0]
        left = min(min(positions), self.head) - 2
        right = max(max(positions), self.head) + 3
        s = []
        for i in range(left, right):
            s.append(self.cells.get(i, self.blank))
        tape_str = "".join(s)
        caret_pos = (self.head - left)
        caret_line = " " * caret_pos + "^"
        return f"{tape_str}\n{caret_line}"
