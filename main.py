"""
Main CLI entry point for the Dog Breed Recommendation Chatbot
"""

import sys
import argparse
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.utils.logger import setup_logger
from src.utils.config_loader import load_config
from src.utils.data_processor import DataProcessor
from src.models.matching_engine import BreedMatchingEngine
from src.models.chatbot import DogBreedChatbot
from src.utils.visualization import VisualizationEngine
from src.utils.helpers import format_recommendations, save_preferences, load_preferences

logger = setup_logger(__name__, "./logs/main.log")


class ChatbotApp:
    """Main application class for the chatbot"""
    
    def __init__(self, config_path: str = "./config/config.yaml"):
        """
        Initialize the application
        
        Args:
            config_path: Path to configuration file
        """
        try:
            self.config = load_config(config_path)
            logger.info("✅ Configuration loaded")
        except Exception as e:
            logger.error(f"❌ Failed to load configuration: {str(e)}")
            self.config = {}
        
        self.data_processor = DataProcessor()
        self.matching_engine = None
        self.chatbot = None
        self.viz_engine = VisualizationEngine()
        self.df_traits = None
        self.df_fci = None
        self.df_data = None
    
    def load_data(self):
        """Load breed data from local files and URLs"""
        logger.info("📥 Loading data...")
        
        # Try loading traits from local file first
        traits_path = self.config.get('data', {}).get('local_traits_path', './data/breed_traits.csv')
        self.df_traits = self.data_processor.load_breed_data_from_file(traits_path)
        
        # If local fails, try URL
        if self.df_traits is None:
            traits_url = self.config.get('data', {}).get('traits_url')
            if traits_url:
                self.df_traits = self.data_processor.load_breed_data_from_url(traits_url)
        
        # Load FCI data
        fci_url = self.config.get('data', {}).get('fci_url')
        if fci_url:
            self.df_fci = self.data_processor.load_breed_data_from_url(fci_url)
        
        # Normalize traits
        if self.df_traits is not None:
            trait_cols = self.df_traits.columns[1:].tolist()
            self.df_traits = self.data_processor.normalize_traits(self.df_traits, trait_cols)
            
            # Initialize matching engine
            self.matching_engine = BreedMatchingEngine(self.df_traits)
            self.chatbot = DogBreedChatbot(self.matching_engine)
            
            logger.info("✅ Data loaded successfully")
            return True
        
        logger.error("❌ Could not load trait data")
        return False
    
    def interactive_mode(self):
        """Run chatbot in interactive mode"""
        if self.chatbot is None:
            print("❌ Chatbot not initialized. Load data first.")
            return
        
        print("\n" + "="*70)
        print("🐕 DOG BREED RECOMMENDATION CHATBOT")
        print("="*70)
        print("\nTell me about your lifestyle and preferences!")
        print("Type 'recommend' to get breed recommendations")
        print("Type 'reset' to start over")
        print("Type 'quit' to exit\n")
        
        while True:
            try:
                user_input = input("👤 You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() == 'quit':
                    print("\n👋 Goodbye!")
                    break
                
                if user_input.lower() == 'reset':
                    self.chatbot.reset_preferences()
                    print("🔄 Preferences reset\n")
                    continue
                
                if user_input.lower() == 'recommend':
                    recommendations = self.chatbot.get_recommendations(
                        top_k=self.config.get('recommendations', {}).get('top_k', 3)
                    )
                    
                    if recommendations:
                        print(format_recommendations(recommendations))
                    else:
                        print("\n⚠️ Please tell me more about your preferences first!\n")
                    continue
                
                # Process normal input
                response = self.chatbot.generate_response(user_input)
                print(f"🤖 Bot: {response}\n")
                
                # Show current preferences
                prefs = self.chatbot.get_preferences_summary()
                if prefs:
                    print(f"💭 Current preferences: {len(prefs)} traits noted\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!")
                break
            except Exception as e:
                logger.error(f"Error in interactive mode: {str(e)}")
                print(f"❌ Error: {str(e)}")
    
    def demo_mode(self):
        """Run demo with predefined inputs"""
        if self.chatbot is None:
            print("❌ Chatbot not initialized. Load data first.")
            return
        
        print("\n" + "="*70)
        print("🐕 DOG BREED RECOMMENDATION CHATBOT - DEMO")
        print("="*70 + "\n")
        
        # Demo conversation
        demo_inputs = [
            "I am very active and love outdoor activities with high energy.",
            "I have young children and need a dog that is affectionate and good with kids.",
            "I have limited grooming time so I prefer low shedding breeds."
        ]
        
        for user_input in demo_inputs:
            print(f"👤 You: {user_input}")
            response = self.chatbot.generate_response(user_input)
            print(f"🤖 Bot: {response}")
            prefs = self.chatbot.get_preferences_summary()
            print(f"💭 Preferences: {prefs}\n")
        
        # Get recommendations
        recommendations = self.chatbot.get_recommendations(
            top_k=self.config.get('recommendations', {}).get('top_k', 3)
        )
        
        print(format_recommendations(recommendations))


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="🐕 Dog Breed Recommendation Chatbot"
    )
    parser.add_argument(
        '--mode',
        choices=['interactive', 'demo'],
        default='interactive',
        help='Running mode (default: interactive)'
    )
    parser.add_argument(
        '--config',
        default='./config/config.yaml',
        help='Path to configuration file'
    )
    parser.add_argument(
        '--generate-images',
        action='store_true',
        help='Generate synthetic breed images'
    )
    
    args = parser.parse_args()
    
    logger.info("🚀 Starting Dog Breed Recommendation Chatbot")
    
    # Initialize app
    app = ChatbotApp(args.config)
    
    # Load data
    if not app.load_data():
        logger.error("Failed to initialize application")
        sys.exit(1)
    
    # Generate images if requested
    if args.generate_images:
        logger.info("📸 Generating synthetic images...")
        breeds = app.config.get('selected_breeds', [])
        output_dir = app.config.get('data', {}).get('breed_data_dir', './dog_breed_data')
        images_per_breed = app.config.get('images', {}).get('images_per_breed', 5)
        
        image_dict = app.data_processor.generate_breed_images(
            breeds, output_dir, images_per_breed
        )
        
        # Create dataset
        app.df_data = app.data_processor.create_dataset_from_images(image_dict, breeds)
    
    # Run application
    if args.mode == 'demo':
        app.demo_mode()
    else:
        app.interactive_mode()


if __name__ == '__main__':
    main()
