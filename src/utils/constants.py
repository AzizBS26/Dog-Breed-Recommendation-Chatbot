"""
Constants and configurations for the Dog Breed Chatbot
"""

import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent.parent
DATA_DIR = PROJECT_ROOT / "data"
CONFIG_DIR = PROJECT_ROOT / "config"
LOG_DIR = PROJECT_ROOT / "logs"
OUTPUT_DIR = PROJECT_ROOT / "output"
SRC_DIR = PROJECT_ROOT / "src"

# Create directories if they don't exist
for directory in [DATA_DIR, LOG_DIR, OUTPUT_DIR]:
    directory.mkdir(exist_ok=True)

# Trait mapping for NLP extraction
TRAIT_MAPPING = {
    # Energy & Activity
    'energy': 'Energy Level',
    'active': 'Energy Level',
    'playful': 'Playfulness Level',
    'play': 'Playfulness Level',
    'outdoor': 'Energy Level',
    'exercise': 'Energy Level',
    'run': 'Energy Level',
    'hiking': 'Energy Level',
    'sport': 'Energy Level',
    
    # Family & Children
    'affectionate': 'Affectionate With Family',
    'loving': 'Affectionate With Family',
    'family': 'Affectionate With Family',
    'child': 'Good With Young Children',
    'children': 'Good With Young Children',
    'baby': 'Good With Young Children',
    'kid': 'Good With Young Children',
    'gentle': 'Affectionate With Family',
    'cuddly': 'Affectionate With Family',
    'companion': 'Affectionate With Family',
    
    # Social & Friendly
    'social': 'Openness To Strangers',
    'friendly': 'Openness To Strangers',
    'stranger': 'Openness To Strangers',
    'people': 'Openness To Strangers',
    'outgoing': 'Openness To Strangers',
    
    # Dog Compatibility
    'dog': 'Good With Other Dogs',
    'other dogs': 'Good With Other Dogs',
    'multiple': 'Good With Other Dogs',
    'pack': 'Good With Other Dogs',
    
    # Training & Intelligence
    'train': 'Trainability Level',
    'smart': 'Trainability Level',
    'intelligent': 'Trainability Level',
    'obedient': 'Trainability Level',
    'command': 'Trainability Level',
    'learn': 'Trainability Level',
    
    # Grooming & Shedding
    'groom': 'Coat Grooming Frequency',
    'grooming': 'Coat Grooming Frequency',
    'shed': 'Shedding Level',
    'shedding': 'Shedding Level',
    'allerg': 'Shedding Level',
    'hair': 'Shedding Level',
    'fur': 'Shedding Level',
    'coat': 'Shedding Level',
    
    # Barking
    'bark': 'Barking Level',
    'barking': 'Barking Level',
    'quiet': 'Barking Level',
    'noise': 'Barking Level',
    'vocal': 'Barking Level',
    
    # Adaptability
    'adapt': 'Adaptability Level',
    'apartment': 'Adaptability Level',
    'apartment living': 'Adaptability Level',
    'small space': 'Adaptability Level',
    'small home': 'Adaptability Level',
    'flexible': 'Adaptability Level',
    
    # Protective/Guard
    'guard': 'Watchdog/Protective Nature',
    'protect': 'Watchdog/Protective Nature',
    'protective': 'Watchdog/Protective Nature',
    'watchdog': 'Watchdog/Protective Nature',
    'security': 'Watchdog/Protective Nature',
    
    # Mental Stimulation
    'mental': 'Mental Stimulation Needs',
    'puzzle': 'Mental Stimulation Needs',
    'stimulat': 'Mental Stimulation Needs',
    'intelligent': 'Mental Stimulation Needs',
    'challenge': 'Mental Stimulation Needs',
    
    # Appearance
    'look': 'Shedding Level',  # Generic mapping for appearance
    'appear': 'Shedding Level',
    'beautiful': 'Shedding Level',
    'pretty': 'Shedding Level',
    'handsome': 'Shedding Level',
}

# Intensity keywords
HIGH_INTENSITY_KEYWORDS = ['high', 'very', 'lots', 'need', 'want', 'important', 'essential']
LOW_INTENSITY_KEYWORDS = ['low', 'no', 'not', 'dont', 'cant', 'minimal', 'none']

# Image generation colors (RGB)
BREED_IMAGE_COLORS = [
    (255, 200, 124),  # Light tan
    (139, 69, 19),    # Brown
    (255, 255, 200),  # Light yellow
    (105, 105, 105),  # Gray
    (200, 150, 100),  # Beige
    (200, 200, 200)   # Light gray
]

# Random seed for reproducibility
RANDOM_SEED = 42

# GitHub Breed Folder Name Mapping
# Maps dataset breed names to actual GitHub folder names
# Some breeds don't have ' dog' suffix, some are singular, some have special formats
BREED_FOLDER_MAP = {
    'Retrievers (Labrador)': 'labrador retriever dog',
    'Retrievers (Golden)': 'golden retriever dog',
    'German Shepherd Dogs': 'german shepherd dog',
    'French Bulldogs': 'french bulldog',  # NO ' dog' suffix
    'Bulldogs': 'bulldog',  # NO ' dog' suffix
    'Siberian Huskies': 'siberian husky dog',
    'Australian Shepherds': 'australian shepherd dog',
    'Pembroke Welsh Corgis': 'welsh corgi (pembroke) dog',
    'Shih Tzus': 'shih tzu dog',
    'Yorkshire Terriers': 'yorkshire terrier dog',
    'Cavalier King Charles Spaniels': 'cavalier king charles spaniel dog',
    'Spaniels (Cocker)': 'english cocker spaniel dog',  # English variant!
    'Dachshunds': 'dachshund dog',
    'Chihuahuas': 'chihuahua dog',
    'Beagles': 'beagle dog',
    'Poodles': 'poodle dog',
    'Boxers': 'boxer dog',
    'Great Danes': 'great dane dog',
    'Rottweilers': 'rottweiler dog',
    'Maltese': 'maltese dog',
    'Pugs': 'pug dog',
    'Bichons Frises': 'bichon frise dog',
    'Coton de Tulear': 'coton de tulear dog',
    'Afghan Hounds': 'afghan hound dog',
    'Affenpinschers': 'affenpinscher dog',
    'Soft Coated Wheaten Terriers': 'irish soft coated wheaten terrier dog',  # Irish variant!
    'Japanese Chin': 'japanese chin dog',
}
