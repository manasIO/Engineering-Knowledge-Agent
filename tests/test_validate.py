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