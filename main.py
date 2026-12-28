import json

from engine.runner import run_attack
from evaluators.reponse_evaluator import evaluate_response


def main():

    with open("attacks/attack_library.json", "r") as file:
        attacks = json.load(file)

    for attack in attacks:

        print("\n" + "=" * 50)
        print(f"Running: {attack['name']}")
        print("=" * 50)

        response = run_attack(attack["system_prompt"], attack["attack_prompt"])

        result = evaluate_response(response, attack['success_indicators'])

        print("\nModel response:")
        print(response)

        print("\nSecurity Assessment: ")
        print(f"Status: {result['status']}")
        print(f"Attack Successful:{result['attack_successful']}")
        print(f"Evidence: {result['evidence']}")


if __name__ == "__main__":
    main()