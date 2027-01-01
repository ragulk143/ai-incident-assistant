
import json
from pathlib import Path

from rag import RAGEngine

EVAL_FILE = Path("eval.jsonl")
TOP_K = 3
MIN_HIT_RATE = 0.80


def load_questions():
    """Load evaluation questions from JSONL."""
    questions = []

    with EVAL_FILE.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if not line.strip():
                continue

            try:
                questions.append(json.loads(line))
            except json.JSONDecodeError as error:
                raise ValueError(
                    f"Invalid JSON at line {line_number}: {error}"
                )

    if not questions:
        raise ValueError("No evaluation questions found.")

    return questions


def main():
    print("Loading evaluation questions...")
    questions = load_questions()

    print(f"Total questions: {len(questions)}")
    print("Building RAG index...")

    rag = RAGEngine()
    rag.build_index()

    hits = 0
    failures = []

    print("\nRunning retrieval evaluation...\n")

    for number, item in enumerate(questions, start=1):
        query = item["q"]
        expected = item["expect"]

        results = rag.search(query, top_k=TOP_K)

        retrieved_files = [
            result["source"] for result in results
        ]

        if expected in retrieved_files:
            hits += 1
            status = "PASS"
        else:
            status = "FAIL"
            failures.append({
                "question": query,
                "expected": expected,
                "retrieved": retrieved_files
            })

        print(f"[{status}] {number}/{len(questions)}: {query}")

    hit_rate = hits / len(questions)

    print("\n========== EVALUATION RESULTS ==========")
    print(f"Total questions : {len(questions)}")
    print(f"Correct hits    : {hits}")
    print(f"Failed hits     : {len(failures)}")
    print(f"HitRate@3       : {hit_rate:.2%}")
    print(f"Required        : {MIN_HIT_RATE:.0%}")

    if failures:
        print("\nFailed questions:")
        for failure in failures:
            print(f"\nQuestion : {failure['question']}")
            print(f"Expected : {failure['expected']}")
            print(f"Retrieved: {failure['retrieved']}")

    if hit_rate < MIN_HIT_RATE:
        print("\nEVALUATION FAILED")
        raise SystemExit(1)

    print("\nEVALUATION PASSED")


if __name__ == "__main__":
    main()
