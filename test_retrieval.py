
import pytest

from modules.retrieval import search_knowledge_base


def test_payment_api_error():
    results = search_knowledge_base(
        "My payment API is returning HTTP 500"
    )
    assert results
    assert results[0]["id"] == "KB-001"


def test_database_connection_failure():
    results = search_knowledge_base(
        "The database connection is refused"
    )
    assert results
    assert results[0]["id"] == "KB-003"


def test_authentication_failure():
    results = search_knowledge_base(
        "API returns 401 Unauthorized"
    )
    assert results
    assert results[0]["id"] == "KB-004"


def test_unrelated_issue():
    results = search_knowledge_base(
        "My laptop screen is broken"
    )
    assert results == []


def test_empty_query():
    results = search_knowledge_base("")
    assert results == []



import pytest


@pytest.mark.parametrize(
    "query, expected_id",
    [
        (
            "Customer's payment was declined by the gateway",
            "KB-006"
        ),
        (
            "Customer was charged twice for the same payment",
            "KB-007"
        ),
        (
            "Payment transaction is still pending",
            "KB-008"
        ),
        (
            "API returns 429 Too Many Requests",
            "KB-009"
        ),
        (
            "API returns 403 Forbidden despite successful authentication",
            "KB-010"
        ),
        (
            "API returns 404 endpoint not found",
            "KB-011"
        ),
        (
            "DNS lookup cannot resolve the server hostname",
            "KB-012"
        ),
        (
            "Server memory usage is high and application reports out of memory",
            "KB-013"
        ),
        (
            "Application returns 503 Service Unavailable",
            "KB-014"
        ),
        (
            "Webhook notifications are not reaching my application",
            "KB-015"
        ),
        ("The payment is taking too long to respond", "KB-002"),
        ("The application is not receiving payment notifications",   "KB-015"),
        ("The website is not accessible because the server is down", "KB-014"),
    ]
)
def test_new_knowledge_base_scenarios(query, expected_id):
    results = search_knowledge_base(query)

    assert results, f"No results found for: {query}"
    assert results[0]["id"] == expected_id
