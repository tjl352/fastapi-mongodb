from fastapi.testclient import TestClient

from app.database import get_collection
from app.main import app


class FakeCollection:
    # Stand-in for the real MongoDB collection so tests never need a live database.
    def find_one(self, query: dict) -> dict:
        return {
            "_id": query["_id"],
            "profileName": "Senior Software Engineer Automation",
        }


def test_get_resume() -> None:
    resume_id = "thomas-lee"

    # FastAPI's normal testing pattern: swap get_collection for a fake during this test.
    # The lambda is a short "when asked for a collection, return FakeCollection()".
    app.dependency_overrides[get_collection] = lambda: FakeCollection()

    response = TestClient(app).get(f"/resumes/{resume_id}")

    assert response.status_code == 200
    assert response.json() == {
        "_id": "thomas-lee",
        "profileName": "Senior Software Engineer Automation",
    }

    # Clear overrides so later tests get the real dependency again.
    app.dependency_overrides.clear()
