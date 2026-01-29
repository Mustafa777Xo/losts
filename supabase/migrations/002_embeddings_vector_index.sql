CREATE SCHEMA IF NOT EXISTS extensions;
CREATE EXTENSION IF NOT EXISTS vector WITH SCHEMA extensions;

CREATE INDEX IF NOT EXISTS embeddings_vector_hnsw_idx
ON public.embeddings
USING hnsw (vector vector_cosine_ops);
