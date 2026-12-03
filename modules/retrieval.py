
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Locate the knowledge base
BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_PATH = BASE_DIR / "knowledge_base" / "issues.json"

# Retrieval configuration
MIN_SIMILARITY = 0.15
AMBIGUITY_MIN_SCORE = 0.20
AMBIGUITY_MIN_GAP = 0.05


def load_knowledge_base():
    """Load technical issues from the knowledge base."""

    with open(KNOWLEDGE_BASE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def prepare_issue_text(issue):
    """Prepare searchable text with greater emphasis on titles and symptoms."""

    title = issue.get("title", "")
    category = issue.get("category", "")

    symptoms = " ".join(issue.get("symptoms", []))
    causes = " ".join(issue.get("possible_causes", []))
    diagnostics = " ".join(issue.get("diagnostic_checks", []))
    resolutions = " ".join(issue.get("known_resolutions", []))

    return " ".join([
        title,
        title,
        title,
        category,
        category,
        symptoms,
        symptoms,
        symptoms,
        causes,
        diagnostics,
        resolutions
    ])


def search_knowledge_base(query, top_k=3, min_similarity=MIN_SIMILARITY):
    """Find relevant knowledge-base entries using TF-IDF similarity."""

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

        if score < min_similarity:
            continue

        result = issues[index].copy()
        result["similarity_score"] = round(score, 4)

        results.append(result)

        if len(results) >= top_k:
            break

    return results


def is_ambiguous(
    results,
    min_top_score=AMBIGUITY_MIN_SCORE,
    min_gap=AMBIGUITY_MIN_GAP
):
    """Identify competing relevant results using their similarity scores."""

    if len(results) < 2:
        return False

    top_score = results[0]["similarity_score"]
    second_score = results[1]["similarity_score"]

    # Both results must be reasonably relevant
    if second_score < min_top_score:
        return False

    score_gap = top_score - second_score

    return score_gap < min_gap
