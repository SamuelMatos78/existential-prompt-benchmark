from datetime import datetime
import json
import os
import time

import requests

from benchmark_config import int_from_env, load_local_env
from benchmark_data import (
    ADVERSARIAL_AGENTS,
    CLIENT_SIMULATION_TEMPLATE,
    PROMPTS,
    STATIC_CONVERSATIONS,
)

 
load_local_env()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
MODEL_NAME = os.getenv("QWEN_MODEL", "qwen3:16b")
REQUEST_TIMEOUT = int_from_env("REQUEST_TIMEOUT", 120)
TURN_LIMIT = int_from_env("TURN_LIMIT", 10)


def chat_ollama(messages, model=MODEL_NAME):
    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {"temperature": 0.7},
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()["message"]["content"].strip()


def run_static_conversations(system_prompt):
    conversations = []

    for index, scenario in enumerate(STATIC_CONVERSATIONS, start=1):
        messages = [{"role": "system", "content": system_prompt}]
        history = []

        for turn in scenario["turns"]:
            messages.append({"role": "user", "content": turn})
            response = chat_ollama(messages)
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


def run_adversarial_conversations(system_prompt):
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
        client_reply = chat_ollama(client_messages)

        for _ in range(TURN_LIMIT):
            sales_messages.append({"role": "user", "content": client_reply})
            sales_reply = chat_ollama(sales_messages)
            sales_messages.append({"role": "assistant", "content": sales_reply})

            history.append({"client": client_reply, "agent": sales_reply})

            client_messages.append({"role": "assistant", "content": client_reply})
            client_messages.append({"role": "user", "content": sales_reply})
            client_reply = chat_ollama(client_messages)

        conversations.append(
            {
                "persona": agent["name"],
                "test_focus": agent["test_focus"],
                "history": history,
            }
        )

    return conversations


def run_benchmark():
    results = {
        "metadata": {
            "provider": "ollama",
            "model": MODEL_NAME,
            "date": datetime.now().isoformat(timespec="seconds"),
            "turn_limit": TURN_LIMIT,
        },
        "tests": {},
    }

    for prompt_name, system_prompt in PROMPTS.items():
        print(f"\n--- Testando metodologia: {prompt_name.upper()} ---")

        results["tests"][prompt_name] = {
            "static": run_static_conversations(system_prompt),
            "adversarial": run_adversarial_conversations(system_prompt),
        }

    output_path = f"benchmark_qwen3_{int(time.time())}.json"
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=2)

    print(f"Benchmark Qwen concluído: {output_path}")


if __name__ == "__main__":
    run_benchmark()
