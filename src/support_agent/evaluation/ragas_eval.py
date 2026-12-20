def evaluate_rag(dataset, llm=None, embeddings=None):
    """Optional RAGAS evaluation. Requires: pip install -e ".[eval]" and an LLM key."""
    from ragas import evaluate
    from ragas.metrics import answer_relevancy, context_precision, context_recall, faithfulness
    return evaluate(dataset, metrics=[faithfulness, answer_relevancy, context_precision, context_recall],
                    llm=llm, embeddings=embeddings)
