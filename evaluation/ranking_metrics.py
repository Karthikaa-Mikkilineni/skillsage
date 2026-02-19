"""
Ranking evaluation metrics.

Implements NDCG@k, MRR, Precision@k, and Recall@k.
"""

import numpy as np
from typing import List, Dict, Tuple


def ndcg_at_k(ranked_items: List[int], relevant_items: List[int], k: int = 5) -> float:
    """
    Compute Normalized Discounted Cumulative Gain @ k.
    
    Args:
        ranked_items: List of ranked item IDs
        relevant_items: List of relevant item IDs
        k: Cutoff position
        
    Returns:
        NDCG@k score (0-1)
    """
    # Compute DCG
    dcg = 0.0
    for i, item_id in enumerate(ranked_items[:k]):
        relevance = 1.0 if item_id in relevant_items else 0.0
        dcg += relevance / np.log2(i + 2)
    
    # Compute IDCG (ideal DCG)
    idcg = 0.0
    for i in range(min(k, len(relevant_items))):
        idcg += 1.0 / np.log2(i + 2)
    
    # Compute NDCG
    if idcg == 0:
        return 0.0
    
    return dcg / idcg


def mrr(ranked_items: List[int], relevant_items: List[int]) -> float:
    """
    Compute Mean Reciprocal Rank.
    
    Args:
        ranked_items: List of ranked item IDs
        relevant_items: List of relevant item IDs
        
    Returns:
        MRR score (0-1)
    """
    for i, item_id in enumerate(ranked_items):
        if item_id in relevant_items:
            return 1.0 / (i + 1)
    
    return 0.0


def precision_at_k(ranked_items: List[int], relevant_items: List[int], k: int = 5) -> float:
    """
    Compute Precision @ k.
    
    Args:
        ranked_items: List of ranked item IDs
        relevant_items: List of relevant item IDs
        k: Cutoff position
        
    Returns:
        Precision@k score (0-1)
    """
    if k == 0:
        return 0.0
    
    relevant_count = sum(1 for item in ranked_items[:k] if item in relevant_items)
    return relevant_count / k


def recall_at_k(ranked_items: List[int], relevant_items: List[int], k: int = 5) -> float:
    """
    Compute Recall @ k.
    
    Args:
        ranked_items: List of ranked item IDs
        relevant_items: List of relevant item IDs
        k: Cutoff position
        
    Returns:
        Recall@k score (0-1)
    """
    if len(relevant_items) == 0:
        return 0.0
    
    relevant_count = sum(1 for item in ranked_items[:k] if item in relevant_items)
    return relevant_count / len(relevant_items)


def f1_at_k(ranked_items: List[int], relevant_items: List[int], k: int = 5) -> float:
    """
    Compute F1 score @ k.
    
    Args:
        ranked_items: List of ranked item IDs
        relevant_items: List of relevant item IDs
        k: Cutoff position
        
    Returns:
        F1@k score (0-1)
    """
    precision = precision_at_k(ranked_items, relevant_items, k)
    recall = recall_at_k(ranked_items, relevant_items, k)
    
    if precision + recall == 0:
        return 0.0
    
    return 2 * (precision * recall) / (precision + recall)


def evaluate_ranking(
    ranked_items: List[int],
    relevant_items: List[int],
    k: int = 5
) -> Dict[str, float]:
    """
    Compute all ranking metrics.
    
    Args:
        ranked_items: List of ranked item IDs
        relevant_items: List of relevant item IDs
        k: Cutoff position
        
    Returns:
        Dictionary with all metrics
    """
    return {
        "ndcg@k": ndcg_at_k(ranked_items, relevant_items, k),
        "mrr": mrr(ranked_items, relevant_items),
        "precision@k": precision_at_k(ranked_items, relevant_items, k),
        "recall@k": recall_at_k(ranked_items, relevant_items, k),
        "f1@k": f1_at_k(ranked_items, relevant_items, k)
    }
