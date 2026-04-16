class NotionClient:
    """Stub mapping layer cho Notion."""

    def map_payload(self, payload: dict, field_mapping: dict) -> dict:
        return {field_mapping.get(k, k): v for k, v in payload.items()}
