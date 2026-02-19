"""
Skill extraction evaluation metrics.

Implements precision, recall, and F1 for skill extraction tasks.
"""

from typing import List, Dict, Set, Tuple


def compute_precision(predicted: List[str], gold: List[str]) -> float:
    """
    Compute precision for skill extraction.
    
    Args:
        predicted: Predicted skills
        gold: Gold standard skills
        
    Returns:
        Precision score (0-1)
    """
    if len(predicted) == 0:
        return 0.0
    
    predicted_set = set(s.lower() for s in predicted)
    gold_set = set(s.lower() for s in gold)
    
    correct = len(predicted_set & gold_set)
    return correct / len(predicted_set)


def compute_recall(predicted: List[str], gold: List[str]) -> float:
    """
    Compute recall for skill extraction.
    
    Args:
        predicted: Predicted skills
        gold: Gold standard skills
        
    Returns:
        Recall score (0-1)
    """
    if len(gold) == 0:
        return 0.0
    
    predicted_set = set(s.lower() for s in predicted)
    gold_set = set(s.lower() for s in gold)
    
    correct = len(predicted_set & gold_set)
    return correct / len(gold_set)


def compute_f1(predicted: List[str], gold: List[str]) -> float:
    """
    Compute F1 score for skill extraction.
    
    Args:
        predicted: Predicted skills
        gold: Gold standard skills
        
    Returns:
        F1 score (0-1)
    """
    precision = compute_precision(predicted, gold)
    recall = compute_recall(predicted, gold)
    
    if precision + recall == 0:
        return 0.0
    
    return 2 * (precision * recall) / (precision + recall)


def evaluate_extraction(predicted: List[str], gold: List[str]) -> Dict[str, float]:
    """
    Compute all extraction metrics.
    
    Args:
        predicted: Predicted skills
        gold: Gold standard skills
        
    Returns:
        Dictionary with all metrics
    """
    return {
        "precision": compute_precision(predicted, gold),
        "recall": compute_recall(predicted, gold),
        "f1": compute_f1(predicted, gold)
    }


def compute_exact_match(predicted: List[str], gold: List[str]) -> float:
    """
    Compute exact match (all skills match).
    
    Args:
        predicted: Predicted skills
        gold: Gold standard skills
        
    Returns:
        Exact match score (0 or 1)
    """
    predicted_set = set(s.lower() for s in predicted)
    gold_set = set(s.lower() for s in gold)
    
    return 1.0 if predicted_set == gold_set else 0.0


def compute_partial_match(predicted: List[str], gold: List[str]) -> float:
    """
    Compute partial match (Jaccard similarity).
    
    Args:
        predicted: Predicted skills
        gold: Gold standard skills
        
    Returns:
        Jaccard similarity (0-1)
    """
    predicted_set = set(s.lower() for s in predicted)
    gold_set = set(s.lower() for s in gold)
    
    if len(predicted_set | gold_set) == 0:
        return 0.0
    
    intersection = len(predicted_set & gold_set)
    union = len(predicted_set | gold_set)
    
    return intersection / union
