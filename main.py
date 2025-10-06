import json
import argparse
from turing_machine import TuringMachine

def main():
    parser = argparse.ArgumentParser(description="Simulador de Máquina de Turing (CLI)")
    parser.add_argument("--config", required=True, help="Ruta al archivo JSON con la MT")
    parser.add_argument("--input", default="", help="Cadena de entrada para la cinta (ej. 0011)")
    parser.add_argument("--max-steps", type=int, default=500, help="Límite de pasos")
    parser.add_argument("--mode", choices=["auto", "step"], default="auto", help="auto o paso-a-paso")
    args = parser.parse_args()

    with open(args.config, "r", encoding="utf-8") as f:
        config = json.load(f)

    tm = TuringMachine.from_config(config, args.input)

    if args.mode == "step":
        print("Ejecutando en modo paso-a-paso. Presiona ENTER para avanzar, q para salir.\n")
        while tm.state not in tm.accept_states | tm.reject_states and tm.step_count < args.max_steps:
            print(f"Paso {tm.step_count}: estado={tm.state}\n{tm.tape.to_string()}\n")
            cmd = input("ENTER = siguiente paso | q = salir > ").strip().lower()
            if cmd == "q":
                break
            progressed = tm.step()
            if not progressed:
                break
        print(f"Estado final: {tm.state}\n{tm.tape.to_string()}\n")
        print("Resultado:", "ACEPTADA" if tm.state in tm.accept_states else "RECHAZADA")
    else:
        tm.run(max_steps=args.max_steps, verbose=True)

if __name__ == "__main__":
    main()
