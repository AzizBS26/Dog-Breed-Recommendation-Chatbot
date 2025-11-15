"""
Helper utilities for the chatbot application
"""

import json
from typing import Any, Dict, List
from pathlib import Path

from src.utils.logger import setup_logger

logger = setup_logger(__name__, "./logs/helpers.log")


def save_preferences(preferences: Dict[str, float], output_file: str):
    """
    Save user preferences to JSON file
    
    Args:
        preferences: Dictionary of preferences
        output_file: Path to output file
    """
    try:
        Path(output_file).parent.mkdir(parents=True, exist_ok=True)
        with open(output_file, 'w') as f:
            json.dump(preferences, f, indent=2)
        logger.info(f"✅ Saved preferences to {output_file}")
    except Exception as e:
        logger.error(f"❌ Failed to save preferences: {str(e)}")


def load_preferences(input_file: str) -> Dict[str, float]:
    """
    Load user preferences from JSON file
    
    Args:
        input_file: Path to input file
        
    Returns:
        Dictionary of preferences or empty dict if file not found
    """
    try:
        if not Path(input_file).exists():
            logger.warning(f"Preferences file not found: {input_file}")
            return {}
        
        with open(input_file, 'r') as f:
            preferences = json.load(f)
        
        logger.info(f"✅ Loaded preferences from {input_file}")
        return preferences
    except Exception as e:
        logger.error(f"❌ Failed to load preferences: {str(e)}")
        return {}


def format_recommendations(recommendations: List[tuple]) -> str:
    """
    Format recommendations for display
    
    Args:
        recommendations: List of (breed_name, score) tuples
        
    Returns:
        Formatted string
    """
    if not recommendations:
        return "No recommendations available"
    
    output = "\n" + "=" * 70 + "\n"
    output += "🎉 TOP RECOMMENDED BREEDS\n"
    output += "=" * 70 + "\n\n"
    
    for rank, (breed, score) in enumerate(recommendations, 1):
        match_pct = score * 100
        output += f"#{rank}. {breed} | Match: {round(match_pct, 1)}%\n"
    
    return output


def validate_breed_name(breed_name: str, available_breeds: List[str]) -> bool:
    """
    Check if breed name is available
    
    Args:
        breed_name: Breed name to validate
        available_breeds: List of available breeds
        
    Returns:
        True if breed exists, False otherwise
    """
    return any(b.lower() == breed_name.lower() for b in available_breeds)
