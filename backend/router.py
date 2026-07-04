def classify_question(question):

    question = question.lower().strip()

    greetings = [
        "hi",
        "hello",
        "hey",
        "thanks",
        "thank you",
        "bye",
        "good morning",
        "good afternoon",
        "good evening"
    ]

    complex_keywords = [
        "explain",
        "difference",
        "compare",
        "algorithm",
        "python",
        "machine learning",
        "deep learning",
        "database",
        "sql",
        "flask",
        "fastapi",
        "rag",
        "langchain",
        "vector",
        "embedding",
        "api",
        "code",
        "implement"
    ]

    if question in greetings:
        return {
            "type": "Simple",
            "model": "FAST"
        }

    if any(keyword in question for keyword in complex_keywords):
        return {
            "type": "Complex",
            "model": "COMPLEX"
        }

    if len(question.split()) <= 5:
        return {
            "type": "Simple",
            "model": "FAST"
        }

    return {
        "type": "Complex",
        "model": "COMPLEX"
    }