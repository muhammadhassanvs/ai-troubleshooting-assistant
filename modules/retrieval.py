
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Locate the knowledge base
BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_PATH = BASE_DIR / "knowledge_base" / "issues.json"


def load_knowledge_base():
    """Load technical issues from the JSON knowledge base."""

    with open(KNOWLEDGE_BASE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def prepare_issue_text(issue):
    """Combine relevant fields into searchable text."""

    fields = [
        issue.get("title", ""),
        issue.get("category", ""),
        *issue.get("symptoms", []),
        *issue.get("possible_causes", []),
        *issue.get("diagnostic_checks", []),
        *issue.get("known_resolutions", [])
    ]

    return " ".join(fields)


def search_knowledge_base(query, top_k=3, min_similarity=0.15):
    """Find relevant knowledge-base entries."""

    if not query or not query.strip():
        return []

    issues = load_knowledge_base()

    if not issues:
        return []

    documents = [
        prepare_issue_text(issue)
        for issue in issues
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    try:
        document_vectors = vectorizer.fit_transform(documents)
        query_vector = vectorizer.transform([query])

    except ValueError:
        return []

    similarity_scores = cosine_similarity(
        query_vector,
        document_vectors
    ).flatten()

    ranked_indices = similarity_scores.argsort()[::-1]

    results = []

    for index in ranked_indices:

        score = float(similarity_scores[index])

        # Ignore weak matches
        if score < min_similarity:
            continue

        result = issues[index].copy()
        result["similarity_score"] = round(score, 4)

        results.append(result)

        if len(results) >= top_k:
            break

    return results
