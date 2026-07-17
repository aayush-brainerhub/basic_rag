from pydantic import BaseModel


class IngestionRequest(BaseModel):
    file_path: str

    # user_id: str

    # namespace: str

    # metadata: dict