"""
Dog Breed Chatbot with NLP preference extraction
"""

from typing import Dict, List, Tuple
from src.models.matching_engine import BreedMatchingEngine
from src.utils.constants import TRAIT_MAPPING, HIGH_INTENSITY_KEYWORDS, LOW_INTENSITY_KEYWORDS
from src.utils.logger import setup_logger

logger = setup_logger(__name__, "./logs/chatbot.log")


class DogBreedChatbot:
    """Interactive chatbot for dog breed recommendations"""
    
    def __init__(self, matching_engine: BreedMatchingEngine):
        """
        Initialize chatbot
        
        Args:
            matching_engine: BreedMatchingEngine instance
        """
        self.engine = matching_engine
        self.user_preferences = {}
        self.trait_mapping = TRAIT_MAPPING
        self.conversation_history = []
        
        logger.info("✅ Chatbot initialized")
    
    def extract_traits_from_text(self, text: str) -> Dict[str, float]:
        """
        Extract breed trait preferences from user text using NLP
        
        Args:
            text: User input text
            
        Returns:
            Dictionary mapping trait names to preference scores (1-5)
        """
        text_lower = text.lower()
        extracted_traits = {}
        
        for keyword, trait in self.trait_mapping.items():
            if keyword in text_lower:
                # Determine intensity level
                if any(word in text_lower for word in HIGH_INTENSITY_KEYWORDS):
                    score = 4
                elif any(word in text_lower for word in LOW_INTENSITY_KEYWORDS):
                    score = 1
                else:
                    score = 3
                
                extracted_traits[trait] = score
        
        logger.debug(f"Extracted {len(extracted_traits)} traits from user input")
        return extracted_traits
    
    def generate_response(self, user_input: str) -> str:
        """
        Generate chatbot response to user input
        
        Args:
            user_input: User message
            
        Returns:
            Chatbot response
        """
        # Extract traits from input
        new_traits = self.extract_traits_from_text(user_input)
        
        # Update user preferences
        self.user_preferences.update(new_traits)
        
        # Store in history
        self.conversation_history.append({
            'user': user_input,
            'traits_extracted': list(new_traits.keys())
        })
        
        # Generate response based on what was extracted
        if not new_traits:
            responses = [
                "Tell me more! Do you prefer dogs that are active, friendly, or calm?",
                "What about their temperament? Are they good with kids or other pets?",
                "Do you have any preferences about size, grooming needs, or training difficulty?",
                "Are you looking for an outdoor adventure buddy or a cozy home companion?"
            ]
            response = responses[len(self.conversation_history) % len(responses)]
        else:
            trait_names = list(new_traits.keys())
            prefs_str = " and ".join([name.lower() for name in trait_names[:2]])
            responses = [
                f"Great! I noted your interest in {prefs_str}. Anything else?",
                f"Perfect! {prefs_str.capitalize()} is important. What else matters to you?",
                f"Got it! You want a dog that is {prefs_str}. Tell me more!",
                "Excellent! Type 'recommend' when you're ready to see my suggestions."
            ]
            response = responses[len(self.conversation_history) % len(responses)]
        
        logger.debug(f"Generated response: {response}")
        return response
    
    def get_recommendations(self, top_k: int = 3) -> List[Tuple[str, float]]:
        """
        Get breed recommendations based on user preferences
        
        Args:
            top_k: Number of recommendations
            
        Returns:
            List of (breed_name, match_percentage) tuples
        """
        if not self.user_preferences:
            logger.warning("No user preferences set")
            return []
        
        pref_vector = self.engine.create_preference_vector(self.user_preferences)
        recommendations = self.engine.find_matches(pref_vector, top_k=top_k)
        
        logger.info(f"Generated {len(recommendations)} recommendations")
        return recommendations
    
    def reset_preferences(self):
        """Reset user preferences and start new conversation"""
        self.user_preferences = {}
        self.conversation_history = []
        logger.info("Preferences reset")
    
    def get_preferences_summary(self) -> Dict[str, float]:
        """
        Get summary of current user preferences
        
        Returns:
            Dictionary of current preferences
        """
        return self.user_preferences.copy()
    
    def get_conversation_history(self) -> List[Dict]:
        """
        Get conversation history
        
        Returns:
            List of conversation entries
        """
        return self.conversation_history.copy()
