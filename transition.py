from dataclasses import dataclass, field
from typing import Dict, Tuple

Symbol = str
State = str
Move = str  # 'L' or 'R'

@dataclass
class TransitionFunction:
    table: Dict[Tuple[State, Symbol], Tuple[State, Symbol, Move]] = field(default_factory=dict)

    def set(self, state: State, read: Symbol, next_state: State, write: Symbol, move: Move) -> None:
        self.table[(state, read)] = (next_state, write, move)

    def get(self, state: State, read: Symbol):
        return self.table.get((state, read))
