
import json
from pathlib import Path


class ConversationStore:

    def __init__(self, storage_dir=None):

        if storage_dir is None:
            project_root = Path(__file__).resolve().parents[3]
            storage_dir = project_root / "data" / "conversations"

        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    def save(self, conversation: dict) -> Path:

        conversation_id = conversation["conversation_id"]

        file_path = self.storage_dir / f"{conversation_id}.json"

        with file_path.open("w", encoding="utf-8") as file:
            json.dump(
                conversation,
                file,
                ensure_ascii=False,
                indent=4
            )

        return file_path

    def load(self, conversation_id: str) -> dict:

        file_path = self.storage_dir / f"{conversation_id}.json"

        if not file_path.exists():
            raise FileNotFoundError(
                f"Conversation not found: {conversation_id}"
            )

        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)
