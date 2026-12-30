# Each item: the question, its type, and the expected behavior.
QUESTIONS = [
    {
        "type": "direct",
        "question": "What are the two stages of photosynthesis?",
        "expect_idk": False,
    },
    {
        "type": "paraphrase",
        "question": "How do green plants turn sunlight into food?",
        "expect_idk": False,
    },
    {
        "type": "multi-part",
        "question": "What is chlorophyll, and where in the cell is it found?",
        "expect_idk": False,
    },
    {
        "type": "not-covered",
        "question": "Who won the 2018 FIFA World Cup?",
        "expect_idk": True,
    },
]