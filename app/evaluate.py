
#pip install ragas datasets
#we use this to measure faithfulness, answer relevance, context precision
#Basically to measure quality of your AI system

from ragas import evaluate
from datasets import Dataset

from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_precision
)

def run_evaluation():
    data = {
        "question": [
            "What is this document about?"
        ],
        "answer": [
            "Generated answer here"
        ],
        "contexts": [
            ["Retrieved chunk 1", "Retrieved chunk 2"]
        ],
        "ground_truth": [
            "Actual answer if known"
        ]
    }

    dataset = Dataset.from_dict(data)

    result = evaluate(
        dataset,
        metrics=[
            faithfulness,
            answer_relevancy,
            context_precision
        ]
    )

    print(result)

if __name__ == "__main__":
    run_evaluation()