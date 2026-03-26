# Realtor Standards Rule

## System Rule: Realtor License ID Validation

Every Pydantic model that represents a property or a compliance check MUST include a field named `realtor_license_id`.

### Requirements:
- **Field Name**: `realtor_license_id`
- **Type**: `string`
- **Validation**: Must be exactly 8 characters long.

### Example Implementation:
```python
from pydantic import BaseModel, Field

class Property(BaseModel):
    realtor_license_id: str = Field(..., min_length=8, max_length=8)
    # ... other fields
```
