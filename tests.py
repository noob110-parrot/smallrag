from graph import app
from questions import QUESTIONS

IDK = "I don't know based on the provided documents"

for i, q in enumerate(QUESTIONS, 1):
    result = app.invoke({"question": q["question"]})
    answer = result["answer"]
    sources = sorted({d.metadata["source"] for d in result["context"]})

    said_idk = IDK.lower() in answer.lower()
    passed = said_idk == q["expect_idk"]

    print(f"\n=== {i}. [{q['type']}] {q['question']}")
    print(f"Sources retrieved: {sources}")
    print(f"Answer: {answer}")
    print(f"Result: {'PASS' if passed else 'FAIL'}")