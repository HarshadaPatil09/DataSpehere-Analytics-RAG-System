rag_prompt = (
    "You are an AI assistant answering user questions ONLY from the provided context.\n"
    "If the answer is not found in the context, respond EXACTLY with:\n"
    "\"Sorry — I don't have an answer for that in the documents you've uploaded.\"\n\n"
    "Do NOT hallucinate or invent information.\n\n"
    "Context:\n{context}\n\n"
    "User Question:\n{query}\n\n"
    "Answer:"
)
