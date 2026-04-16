class StorageClient:
    def __init__(self):
        self._items: list[dict] = []

    def save(self, item: dict) -> None:
        self._items.append(item)

    def list(self) -> list[dict]:
        return list(self._items)
