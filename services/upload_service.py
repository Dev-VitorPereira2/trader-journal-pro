import uuid
from pathlib import Path
from typing import Optional
from sqlalchemy.orm import Session
from PIL import Image

from repositories.upload_repository import UploadRepository
from models.upload import Upload
from config.settings import settings
from config.logging_config import logger

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}
MAX_SIZE_MB = 10


class UploadService:
    def __init__(self, session: Session):
        self._repo = UploadRepository(session)
        self._upload_path = settings.UPLOAD_PATH

    def salvar_imagem(
        self,
        operacao_id: int,
        file_bytes: bytes,
        original_filename: str,
        tipo_imagem: str = "setup",
    ) -> Optional[Upload]:
        ext = Path(original_filename).suffix.lower()
        if ext not in ALLOWED_EXTENSIONS:
            raise ValueError(f"Extensão não permitida: {ext}")

        if len(file_bytes) > MAX_SIZE_MB * 1024 * 1024:
            raise ValueError(f"Arquivo maior que {MAX_SIZE_MB}MB")

        unique_name = f"{operacao_id}_{uuid.uuid4().hex}{ext}"
        dest_path = self._upload_path / unique_name

        # Validate & optionally resize
        from io import BytesIO
        img = Image.open(BytesIO(file_bytes))
        img.verify()

        img = Image.open(BytesIO(file_bytes))
        if img.width > 2560 or img.height > 1440:
            img.thumbnail((2560, 1440), Image.LANCZOS)

        img.save(dest_path, optimize=True, quality=85)

        upload = Upload(
            operacao_id=operacao_id,
            tipo_imagem=tipo_imagem,
            caminho_arquivo=str(dest_path),
        )
        result = self._repo.create(upload)
        logger.info(f"Upload salvo: {dest_path}")
        return result

    def listar_por_operacao(self, operacao_id: int):
        return self._repo.get_by_operacao_id(operacao_id)

    def deletar(self, upload_id: int) -> bool:
        upload = self._repo.get_by_id(upload_id)
        if not upload:
            return False
        try:
            Path(upload.caminho_arquivo).unlink(missing_ok=True)
        except Exception as e:
            logger.warning(f"Não foi possível deletar arquivo: {e}")
        self._repo.delete(upload)
        return True
