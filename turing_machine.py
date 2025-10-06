from dataclasses import dataclass, field
from typing import Set, Dict, List, Tuple
from tape import Tape
from transition import TransitionFunction

@dataclass
class TuringMachine:
    states: Set[str]
    input_alphabet: Set[str]
    tape_alphabet: Set[str]
    blank: str
    start_state: str
    accept_states: Set[str]
    reject_states: Set[str]
    delta: TransitionFunction
    tape: Tape
    state: str = field(init=False)
    step_count: int = field(default=0, init=False)
    history: List[Dict] = field(default_factory=list, init=False)

    def __post_init__(self):
        self.state = self.start_state

    @classmethod
    def from_config(cls, config: Dict, input_string: str):
        tf = TransitionFunction()
        for tr in config["transitions"]:
            tf.set(tr["state"], tr["read"], tr["next_state"], tr["write"], tr["move"])
        return cls(
            states=set(config["states"]),
            input_alphabet=set(config["input_alphabet"]),
            tape_alphabet=set(config["tape_alphabet"]),
            blank=config["blank"],
            start_state=config["start_state"],
            accept_states=set(config["accept_states"]),
            reject_states=set(config["reject_states"]),
            delta=tf,
            tape=Tape.from_input(input_string, blank=config["blank"])
        )

    def step(self) -> bool:
        """Devuelve False si no hay transición (se detiene); True si avanzó un paso."""
        symbol = self.tape.read()
        rule = self.delta.get(self.state, symbol)
        if rule is None:
            # Sin transición: si no es estado final, mandar a rechazo (si existe)
            if self.state not in self.accept_states and self.state not in self.reject_states:
                if self.reject_states:
                    self.state = next(iter(self.reject_states))
            return False

        next_state, write, move = rule
        self.tape.write(write)
        if move.upper().startswith('R'):
            self.tape.move_right()
        else:
            self.tape.move_left()

        self.state = next_state
        self.step_count += 1

        # Guardar traza ligera para debugging/explicación
        self.history.append({
            "step": self.step_count,
            "state": self.state,
            "head": self.tape.head,
            "read_after": self.tape.read(),
            "tape": self.tape.to_string()
        })
        return True

    def run(self, max_steps: int = 1000, verbose: bool = True) -> str:
        # Detector de bucles más robusto: incluye contenido de la cinta (celdas no blancas)
        seen: Set[Tuple[str, int, tuple]] = set()

        def snapshot_key() -> Tuple[str, int, tuple]:
            # Representa la configuración: (estado, posición de cabeza, contenido no-blanco)
            # tape.cells: dict {pos:int -> simbolo:str} sólo guarda no-blancos
            cells_snapshot = tuple(sorted(self.tape.cells.items()))
            return (self.state, self.tape.head, cells_snapshot)

        finals = (self.accept_states | self.reject_states)

        while self.step_count < max_steps and self.state not in finals:
            if verbose:
                print(f"Paso {self.step_count}: estado={self.state}\n{self.tape.to_string()}\n")

            k = snapshot_key()
            if k in seen:
                return "BUCLE/DETENIDO"
            seen.add(k)

            if not self.step():
                break

        if verbose:
            print(f"Paso {self.step_count}: estado={self.state}\n{self.tape.to_string()}\n")

        if self.state in self.accept_states:
            if verbose:
                print("Resultado: ACEPTADA")
            return "ACEPTADA"
        else:
            if verbose:
                print("Resultado: RECHAZADA")
            return "RECHAZADA"
