# Lost | مفقود

A platform that helps reconnect missing and found persons in Sudan. Someone reports a missing or a found person with photos and basic details; the system compares faces against reports of the opposite type and returns likely matches for a person to verify.

Site: [lost-in-sudan.online](https://lost-in-sudan.online/)

## How matching works

1. Each uploaded photo is turned into a 512-dimension face embedding.
2. Embeddings are stored in Postgres with the pgvector extension.
3. A new report is compared against existing reports of the opposite type by vector similarity, and the closest candidates are returned.

Matches are suggestions only. A person confirms them.

## Repository layout

| Path | Contents |
| --- | --- |
| [api/lost](api/lost/) | FastAPI backend: reports, photo upload, face embeddings, similarity search. Setup and schema are in [its README](api/lost/README.md). |
| [views/lost](views/lost/) | Vue 3 and TypeScript frontend, in Arabic and English. |
