def build_context(retrieved_chunks):
    context_parts = []

    for chunk in retrieved_chunks:
        content = chunk["content"]
        metadata = chunk["metadata"]

        source = metadata.get("source", "Unknown")
        page = metadata.get("page", "Unknown")

        context_parts.append(
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content: {content}"
        )

    return "\n\n".join(context_parts)