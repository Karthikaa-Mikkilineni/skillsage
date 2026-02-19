"""
Embeddings module using Sentence-BERT for semantic similarity.

Provides functions to encode text and compute cosine similarity.
"""

import numpy as np
from typing import List, Tuple, Union
import warnings

# Try to import sentence-transformers, with graceful fallback
try:
    from sentence_transformers import SentenceTransformer
    HAS_SBERT = True
except ImportError:
    HAS_SBERT = False
    warnings.warn("sentence-transformers not installed. Using simple TF-IDF fallback.")


class EmbeddingModel:
    """Wrapper for embedding models with SBERT or fallback."""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """
        Initialize embedding model.
        
        Args:
            model_name: Name of the sentence-transformer model to use
        """
        self.model_name = model_name
        self.model = None
        self.use_sbert = False
        
        if HAS_SBERT:
            try:
                self.model = SentenceTransformer(model_name)
                self.use_sbert = True
            except Exception as e:
                warnings.warn(f"Failed to load SBERT model: {e}. Using fallback.")
                self.use_sbert = False
    
    def encode(self, texts: Union[str, List[str]]) -> np.ndarray:
        """
        Encode text(s) to embeddings.
        
        Args:
            texts: Single text string or list of text strings
            
        Returns:
            Numpy array of embeddings (shape: (n, embedding_dim))
        """
        if isinstance(texts, str):
            texts = [texts]
        
        if self.use_sbert and self.model is not None:
            return self.model.encode(texts, convert_to_numpy=True)
        else:
            # Fallback: simple TF-IDF-like encoding
            return self._tfidf_encode(texts)
    
    def _tfidf_encode(self, texts: List[str]) -> np.ndarray:
        """
        Simple TF-IDF-like encoding as fallback.
        
        Args:
            texts: List of text strings
            
        Returns:
            Numpy array of embeddings
        """
        # Build vocabulary
        vocab = set()
        for text in texts:
            words = text.lower().split()
            vocab.update(words)
        
        vocab = sorted(list(vocab))
        vocab_to_idx = {word: idx for idx, word in enumerate(vocab)}
        
        # Create TF vectors
        embeddings = []
        for text in texts:
            vec = np.zeros(len(vocab))
            words = text.lower().split()
            for word in words:
                if word in vocab_to_idx:
                    vec[vocab_to_idx[word]] += 1
            # Normalize
            norm = np.linalg.norm(vec)
            if norm > 0:
                vec = vec / norm
            embeddings.append(vec)
        
        return np.array(embeddings)


def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """
    Compute cosine similarity between two vectors.
    
    Args:
        vec1: First vector
        vec2: Second vector
        
    Returns:
        Cosine similarity score (0 to 1)
    """
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    return float(dot_product / (norm1 * norm2))


def batch_cosine_similarity(vec1: np.ndarray, vec2_array: np.ndarray) -> np.ndarray:
    """
    Compute cosine similarity between one vector and multiple vectors.
    
    Args:
        vec1: Single vector (shape: (embedding_dim,))
        vec2_array: Multiple vectors (shape: (n, embedding_dim))
        
    Returns:
        Array of similarity scores (shape: (n,))
    """
    # Normalize vectors
    vec1_norm = vec1 / (np.linalg.norm(vec1) + 1e-8)
    vec2_norms = vec2_array / (np.linalg.norm(vec2_array, axis=1, keepdims=True) + 1e-8)
    
    # Compute dot products
    similarities = np.dot(vec2_norms, vec1_norm)
    
    return similarities


def find_most_similar(query_embedding: np.ndarray, 
                      candidate_embeddings: np.ndarray,
                      top_k: int = 1) -> List[Tuple[int, float]]:
    """
    Find the most similar candidates to a query embedding.
    
    Args:
        query_embedding: Query embedding vector
        candidate_embeddings: Array of candidate embeddings
        top_k: Number of top results to return
        
    Returns:
        List of (index, similarity_score) tuples, sorted by similarity descending
    """
    similarities = batch_cosine_similarity(query_embedding, candidate_embeddings)
    
    # Get top-k indices
    top_indices = np.argsort(similarities)[::-1][:top_k]
    
    results = [(int(idx), float(similarities[idx])) for idx in top_indices]
    return results


# Global embedding model instance
_embedding_model = None


def get_embedding_model(model_name: str = "all-MiniLM-L6-v2") -> EmbeddingModel:
    """
    Get or create the global embedding model.
    
    Args:
        model_name: Name of the sentence-transformer model
        
    Returns:
        EmbeddingModel instance
    """
    global _embedding_model
    
    if _embedding_model is None:
        _embedding_model = EmbeddingModel(model_name)
    
    return _embedding_model


def encode_texts(texts: Union[str, List[str]], 
                 model_name: str = "all-MiniLM-L6-v2") -> np.ndarray:
    """
    Encode texts using the global embedding model.
    
    Args:
        texts: Text or list of texts to encode
        model_name: Name of the embedding model
        
    Returns:
        Numpy array of embeddings
    """
    model = get_embedding_model(model_name)
    return model.encode(texts)


def semantic_similarity(text1: str, text2: str, 
                       model_name: str = "all-MiniLM-L6-v2") -> float:
    """
    Compute semantic similarity between two texts.
    
    Args:
        text1: First text
        text2: Second text
        model_name: Name of the embedding model
        
    Returns:
        Similarity score (0 to 1)
    """
    model = get_embedding_model(model_name)
    embeddings = model.encode([text1, text2])
    return cosine_similarity(embeddings[0], embeddings[1])
