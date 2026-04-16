class SheetsClient:
    """Stub mapping layer cho Google Sheets."""

    def map_row(self, payload: dict, field_mapping: dict) -> dict:
        return {field_mapping.get(k, k): v for k, v in payload.items()}
