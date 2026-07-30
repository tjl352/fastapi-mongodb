from fastapi import Depends, FastAPI, HTTPException
from pymongo.collection import Collection

from app.database import get_collection
from app.serializers import serialize_resume

app = FastAPI(title="MongoDB Read API")


# Look up a resume by its MongoDB _id string (for example "thomas-lee").
@app.get("/resumes/{resume_id}")
def get_resume(
    resume_id: str,
    collection: Collection = Depends(get_collection),
) -> dict:
    resume = collection.find_one({"_id": resume_id})

    # Missing documents should be 404, not an empty 200 response.
    if resume is None:
        raise HTTPException(status_code=404, detail="Resume not found")

    return serialize_resume(resume)
