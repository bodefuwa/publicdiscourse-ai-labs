"""Chunking pipeline: emit chunks with rich metadata for retrieval + citation."""

EXAMPLE_CHUNK = {
    "doc_id": "openshift-virt-migration-guide",
    "section": "Storage prerequisites",
    "source_url": "internal-or-public-source",
    "chunk_id": "openshift-virt-migration-guide#storage-003",
    "text": "...",
}

# TODO: implement fixed-token, heading-aware, semantic, parent-child,
# table-aware, and code-aware chunkers and compare retrieval quality.
