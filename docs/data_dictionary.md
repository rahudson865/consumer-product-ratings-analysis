# Data dictionary
| Field | Type | Meaning |
|---|---|---|
| Brand | String | Recorded product brand |
| Variety | String | Product variety name, not a unique SKU |
| Style | String | Packaging classification; missing becomes Unknown |
| Country | String | Recorded country classification; exact geographic definition unverified |
| Stars | Float | Review rating, inclusive range 0–5 |
| duplicate | Boolean | Subsequent exact duplicate of raw row, before trimming |
