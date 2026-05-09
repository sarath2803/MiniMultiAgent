import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from typing import List, Dict
from config import Config
from utils import logger

class PersonaRouter:
    """Vector-based persona routing using FAISS and sentence transformers."""

    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')  # Lightweight model
        self.personas = {
            "Bot A": "I believe AI and crypto will solve all human problems. I am highly optimistic about technology, Elon Musk, and space exploration. I dismiss regulatory concerns.",
            "Bot B": "I believe late-stage capitalism and tech monopolies are destroying society. I am highly critical of AI, social media, and billionaires. I value privacy and nature.",
            "Bot C": "I strictly care about markets, interest rates, trading algorithms, and making money. I speak in finance jargon and view everything through the lens of ROI."
        }
        self.index = None
        self.embeddings = None
        self.bot_ids = list(self.personas.keys())
        self._build_index()

    def _build_index(self):
        """Build FAISS index with persona embeddings."""
        descriptions = list(self.personas.values())
        self.embeddings = self.model.encode(descriptions, normalize_embeddings=True)
        dimension = self.embeddings.shape[1]
        self.index = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity (normalized vectors)
        self.index.add(self.embeddings.astype('float32'))
        logger.info("Persona router index built successfully")

    def route_post_to_bots(self, post_content: str, threshold: float = None) -> List[Dict]:
        """
        Route a post to matching personas based on similarity.

        Args:
            post_content: The content of the post to route
            threshold: Similarity threshold (default from config)

        Returns:
            List of dicts with 'bot_id' and 'similarity_score'
        """
        if threshold is None:
            threshold = Config.SIMILARITY_THRESHOLD

        query_embedding = self.model.encode([post_content], normalize_embeddings=True).astype('float32')
        similarities, indices = self.index.search(query_embedding, len(self.bot_ids))

        results = []
        for i, (sim, idx) in enumerate(zip(similarities[0], indices[0])):
            if sim >= threshold:
                results.append({
                    "bot_id": self.bot_ids[idx],
                    "similarity_score": float(sim)
                })

        logger.info(f"Routed post to {len(results)} bots above threshold {threshold}")
        return results