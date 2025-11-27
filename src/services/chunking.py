import re

class ChunkingService:

    @staticmethod
    def sentencewise_chunks(text: str, sent_limit=5, overlap=2):
        sentences = re.split(r'(?<=[.!?]) +', text.strip())

        chunks = []
        i = 0

        while i < len(sentences):
            chunk_sents = sentences[i:i + sent_limit]
            chunk_text = " ".join(chunk_sents)

            chunks.append({
                "text": chunk_text,
                "count": len(chunk_sents)
            })

            i += sent_limit - overlap

        return chunks
