import os
import sys

from dotenv import load_dotenv
from google import genai


DEFAULT_MODEL = "gemini-3.5-flash-lite"


def create_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "No se encontró GEMINI_API_KEY. "
            "Copia .env.example como .env y configura tu clave."
        )

    return genai.Client(api_key=api_key)


def main() -> None:
    load_dotenv()
    model = os.getenv("GEMINI_MODEL", DEFAULT_MODEL)

    try:
        client = create_client()
    except RuntimeError as error:
        print(f"Error de configuración: {error}", file=sys.stderr)
        raise SystemExit(1) from error

    previous_interaction_id: str | None = None

    print("Chat con Gemini")
    print("Comandos: /reset para reiniciar, /exit o /quit para salir")
    print()

    while True:
        try:
            user_input = input("Tú: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nTerminando conversación...")
            break

        if not user_input:
            continue

        command = user_input.lower()
        if command in {"/exit", "/quit"}:
            print("Terminando conversación...")
            break

        if command == "/reset":
            previous_interaction_id = None
            print("Conversación reiniciada.\n")
            continue

        try:
            interaction_arguments = {
                "model": model,
                "input": user_input,
            }

            if previous_interaction_id is not None:
                interaction_arguments["previous_interaction_id"] = (
                    previous_interaction_id
                )

            interaction = client.interactions.create(
                **interaction_arguments
            )
            previous_interaction_id = interaction.id

            print(
                f"Gemini: {interaction.output_text or 'Sin respuesta'}\n"
            )
        except (
            genai.errors.APIError,
            OSError,
            TypeError,
            ValueError,
        ) as error:
            print(
                f"Error al comunicarse con Gemini: {error}",
                file=sys.stderr,
            )
            print("La conversación no será reiniciada.\n", file=sys.stderr)


if __name__ == "__main__":
    main()
