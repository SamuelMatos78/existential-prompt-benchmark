from datetime import datetime
import json
import os
import time

from openai import OpenAI

from benchmark_config import int_from_env, load_local_env
from benchmark_data import (
    ADVERSARIAL_AGENTS,
    CLIENT_SIMULATION_TEMPLATE,
    PROMPTS,
    STATIC_CONVERSATIONS,
)


load_local_env()

MARITACA_API_KEY = os.getenv("MARITACA_API_KEY")
MODEL_NAME = os.getenv("MARITACA_MODEL", "sabia-3.1")
BASE_URL = os.getenv("MARITACA_BASE_URL", "https://chat.maritaca.ai/api")
SERVICE_TIER = os.getenv("MARITACA_SERVICE_TIER", "flex")
REQUEST_TIMEOUT = int_from_env("REQUEST_TIMEOUT", 120)
TURN_LIMIT = int_from_env("TURN_LIMIT", 10)
MAX_TOKENS = int_from_env("MARITACA_MAX_TOKENS", 350)


def get_client():
    if not MARITACA_API_KEY:
        raise RuntimeError("Defina MARITACA_API_KEY no ambiente ou no arquivo .env.")

    return OpenAI(api_key=MARITACA_API_KEY, base_url=BASE_URL, timeout=REQUEST_TIMEOUT)


def chat_sabia(client, messages, model=MODEL_NAME):
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.7,
        max_tokens=MAX_TOKENS,
        extra_body={"service_tier": SERVICE_TIER},
    )
    return response.choices[0].message.content.strip()


def run_static_conversations(client, system_prompt):
    conversations = []

    for index, scenario in enumerate(STATIC_CONVERSATIONS, start=1):
        messages = [{"role": "system", "content": system_prompt}]
        history = []

        for turn in scenario["turns"]:
            messages.append({"role": "user", "content": turn})
            response = chat_sabia(client, messages)
            messages.append({"role": "assistant", "content": response})
            history.append({"user": turn, "agent": response})

        conversations.append(
            {
                "conv_id": index,
                "scenario_id": scenario["id"],
                "scenario_name": scenario["name"],
                "history": history,
            }
        )

    return conversations


def run_adversarial_conversations(client, system_prompt):
    conversations = []

    for agent in ADVERSARIAL_AGENTS:
        print(f"  Simulando cliente: {agent['name']}")

        sales_messages = [{"role": "system", "content": system_prompt}]
        client_messages = [
            {
                "role": "system",
                "content": CLIENT_SIMULATION_TEMPLATE.format(
                    persona=agent["name"],
                    instruction=agent["instruction"],
                ),
            }
        ]

        history = []
        client_reply = chat_sabia(client, client_messages)

        for _ in range(TURN_LIMIT):
            sales_messages.append({"role": "user", "content": client_reply})
            sales_reply = chat_sabia(client, sales_messages)
            sales_messages.append({"role": "assistant", "content": sales_reply})

            history.append({"client": client_reply, "agent": sales_reply})

            client_messages.append({"role": "assistant", "content": client_reply})
            client_messages.append({"role": "user", "content": sales_reply})
            client_reply = chat_sabia(client, client_messages)

        conversations.append(
            {
                "persona": agent["name"],
                "test_focus": agent["test_focus"],
                "history": history,
            }
        )

    return conversations


def run_benchmark():
    client = get_client()
    results = {
        "metadata": {
            "provider": "maritaca",
            "model": MODEL_NAME,
            "service_tier": SERVICE_TIER,
            "max_tokens": MAX_TOKENS,
            "date": datetime.now().isoformat(timespec="seconds"),
            "turn_limit": TURN_LIMIT,
        },
        "tests": {},
    }

    for prompt_name, system_prompt in PROMPTS.items():
        print(f"\n--- Testando metodologia: {prompt_name.upper()} ---")

        results["tests"][prompt_name] = {
            "static": run_static_conversations(client, system_prompt),
            "adversarial": run_adversarial_conversations(client, system_prompt),
        }

    output_path = f"benchmark_sabia_{int(time.time())}.json"
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=2)

    print(f"Benchmark Sabiá concluído: {output_path}")


if __name__ == "__main__":
    run_benchmark()
