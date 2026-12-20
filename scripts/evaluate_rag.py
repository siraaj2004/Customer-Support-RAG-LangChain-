import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from support_agent.graph.workflow import run_workflow
from support_agent.rag.retriever import tokens


def main():
    questions = json.loads((ROOT / "data/sample/evaluation_questions.json").read_text(encoding="utf-8"))
    passed = 0
    for item in questions:
        result = run_workflow(item["question"], customer_id="evaluation")
        expected = tokens(item["answer"])
        overlap = len(expected & tokens(result.get("answer", ""))) / max(len(expected), 1)
        ok = overlap >= 0.4 and not result.get("need_human")
        passed += ok
        print(f"[{'PASS' if ok else 'FAIL'}] {item['question']}")
        print(f"       Answer: {result.get('answer', '')}")
    print(f"\nEvaluation: {passed}/{len(questions)} passed")
    if passed != len(questions):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
