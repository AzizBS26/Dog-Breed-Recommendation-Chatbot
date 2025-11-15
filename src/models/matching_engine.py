"""
Breed matching engine using cosine similarity
"""

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Tuple, Dict
from src.utils.logger import setup_logger

logger = setup_logger(__name__, "./logs/matching_engine.log")


class BreedMatchingEngine:
    """Match user preferences to dog breeds using similarity metrics"""
    
    def __init__(self, df_traits):
        """
        Initialize matching engine with breed traits
        
        Args:
            df_traits: DataFrame with breed traits (first column is breed name)
        """
        self.df_traits = df_traits.copy()
        self.breed_names = df_traits['Breed'].values
        self.trait_cols = df_traits.columns[1:].tolist()
        self.trait_vectors = df_traits[self.trait_cols].values
        
        logger.info(f"✅ Matching Engine initialized with {len(self.breed_names)} breeds")
        logger.info(f"   Traits: {len(self.trait_cols)}")
    
    def create_preference_vector(self, preferences: Dict[str, float]) -> np.ndarray:
        """
        Create a preference vector from user preferences
        
        Args:
            preferences: Dictionary mapping trait names to scores (0-5)
            
        Returns:
            Normalized preference vector (1, n_traits)
        """
        vector = np.zeros(len(self.trait_cols))
        
        for i, trait in enumerate(self.trait_cols):
            if trait in preferences:
                # Normalize to 0-1 scale
                vector[i] = max(0, min(1, preferences[trait] / 5.0))
        
        return vector.reshape(1, -1)
    
    def find_matches(self, preference_vector: np.ndarray, 
                    top_k: int = 3) -> List[Tuple[str, float]]:
        """
        Find best matching breeds for preference vector
        
        Args:
            preference_vector: User preference vector
            top_k: Number of recommendations to return
            
        Returns:
            List of (breed_name, similarity_score) tuples
        """
        similarities = cosine_similarity(preference_vector, self.trait_vectors)[0]
        top_indices = np.argsort(similarities)[::-1][:top_k]
        
        matches = [(self.breed_names[idx], similarities[idx]) for idx in top_indices]
        
        logger.debug(f"Found {len(matches)} matches")
        return matches
    
    def get_breed_traits(self, breed_name: str) -> Dict[str, float]:
        """
        Get trait values for a specific breed
        
        Args:
            breed_name: Name of the breed
            
        Returns:
            Dictionary mapping trait names to values
        """
        breed_row = self.df_traits[
            self.df_traits['Breed'].str.lower() == breed_name.lower()
        ]
        
        if breed_row.empty:
            logger.warning(f"Breed not found: {breed_name}")
            return {}
        
        return {col: breed_row[col].values[0] for col in self.trait_cols}
    
    def get_all_breeds(self) -> List[str]:
        """
        Get list of all available breeds
        
        Returns:
            List of breed names
        """
        return self.breed_names.tolist()
    
    def compare_breeds(self, breed_names: List[str]) -> Dict[str, Dict[str, float]]:
        """
        Compare multiple breeds
        
        Args:
            breed_names: List of breed names to compare
            
        Returns:
            Dictionary with breed comparisons
        """
        comparison = {}
        for breed in breed_names:
            comparison[breed] = self.get_breed_traits(breed)
        
        return comparison
