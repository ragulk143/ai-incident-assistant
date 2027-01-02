# Corrupted Vector Index

## Symptom
The RAG application cannot load or search its FAISS index.

## Checks
1. Inspect application logs for index loading errors.
2. Check whether the index file exists.
3. Check file size and read permissions.
4. Verify the index dimension matches the embedding model.

## Fix
1. Preserve the corrupted index for investigation.
2. Rebuild the index from the original runbook documents.
3. Verify vector dimensions and index loading.
4. Run retrieval tests before restoring service.

restart_helps: yes
