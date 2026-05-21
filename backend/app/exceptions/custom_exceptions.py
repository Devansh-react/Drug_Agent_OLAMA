from fastapi import HTTPException


class SMILESError(HTTPException):
    def __init__(self, detail: str = "Invalid SMILES"):
        super().__init__(status_code=400, detail=detail)
