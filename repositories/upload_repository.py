from typing import List
from sqlalchemy.orm import Session
from repositories.base_repository import BaseRepository
from models.upload import Upload


class UploadRepository(BaseRepository[Upload]):
    def __init__(self, session: Session):
        super().__init__(Upload, session)

    def get_by_operacao_id(self, operacao_id: int) -> List[Upload]:
        return (
            self.session.query(Upload)
            .filter(Upload.operacao_id == operacao_id)
            .all()
        )
