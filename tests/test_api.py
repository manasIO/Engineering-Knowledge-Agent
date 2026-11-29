import app.api as api_module
from fastapi.testclient import TestClient

client = TestClient(api_module.app)

def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status":"ok"}

def test_ask_success(monkeypatch):
    fake_result = {
        "answer": "Monitor latency [Source 1].",
        "sources": [
            {
                "id": 1,
                "source": "deployment_guide.txt",
                "section": "Monitoring", 
                "distance": 0.42
            }
        ],
        "latency_ms": 12.5
    }

    monkeypatch.setattr(
        api_module,
        "answer_question",
        lambda question: fake_result
    )

    response = client.post(
        "/ask",
        json={
            "question": "What should engineers monitor?"
        }
    )

    assert response.status_code == 200
    data = response.json()

    assert data["answer"] == "Monitor latency [Source 1]."
    assert len(data["sources"]) == 1
    assert data["sources"][0]["section"] == "Monitoring"
    assert data["latency_ms"] == 12.5

def test_ask_rejects_empty_question():
    response = client.post(
        "/ask",
        json={
            "question": ""
        }
    )
    assert response.status_code == 422

def test_ask_rejects_missing_question():
    response = client.post(
        "/ask",
        json={}
    )
    assert response.status_code == 422

def test_ask_handles_service_failure(monkeypatch):

    def failing_service(question):
        raise RuntimeError("Simulated failure")

    monkeypatch.setattr(
        api_module, 
        "answer_question",
        failing_service
    )

    response = client.post(
        "/ask",
        json={
            "question": "What should engineers monitor?"
        }
    )

    assert response.status_code == 500
    assert response.json()["detail"] == "Failed to generate answer"