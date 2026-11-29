from app.validate import extract_citations, validate_citations

def test_extract_basic_citations():
    answer = "Monitor latency [Source 1]."
    citations = extract_citations(answer)
    assert citations == [1]

def test_extract_citations_with_section():
    answer = "Monitor latency [Source 2 (Monitoring)]."
    citations = extract_citations(answer)
    assert citations == [2]

def test_extract_multiple_citations():
    answer = "Review the logs [Source 1] and metrics [Source 3]."
    citations = extract_citations(answer)
    assert citations == [1,3]

def test_invalid_citation():
    answer = "Use PostgreSQL [Source 7]."

    result = validate_citations(
        answer, 
        source_count=3
    )

    assert result["citations"] == [7]
    assert result["invalid_citations"] == [7]
    assert result["all_valid"] is False

def test_valid_citation():
    answer = "Monitor latency [Source 2 (Monitoring)]."

    result = validate_citations(
        answer,
        source_count=3
    )

    assert result["citations"] == [2]
    assert result["invalid_citations"] == []
    assert result["all_valid"] is True

def test_missing_citation():
    answer = "Engineers should monitor latency."

    result = validate_citations(
        answer,
        source_count=3
    )

    assert result["has_citations"] is False # TODO: add has_citations
    assert result["all_valid"] is False