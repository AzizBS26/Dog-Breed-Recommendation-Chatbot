"""
Breed name normalization and GitHub folder mapping for image retrieval
"""

import urllib.parse
from src.utils.constants import BREED_FOLDER_MAP


def normalize_breed_name(breed_name):
    """
    Convert breed name to GitHub folder format.
    Uses explicit mapping first, then falls back to intelligent conversion.
    
    Args:
        breed_name (str): The breed name from the dataset
    
    Returns:
        str: The normalized folder name for GitHub
    
    Examples:
        'Retrievers (Labrador)' -> 'labrador retriever dog'
        'French Bulldogs' -> 'french bulldog'
        'Bulldogs' -> 'bulldog'
        'Afghan Hounds' -> 'afghan hound'
    """
    breed_name = breed_name.strip()
    
    # Replace non-breaking spaces with regular spaces
    breed_name = breed_name.replace('\xa0', ' ').replace('\u00a0', ' ')
    
    # Check if we have an explicit mapping first
    if breed_name in BREED_FOLDER_MAP:
        return BREED_FOLDER_MAP[breed_name]
    
    # Fallback: intelligent conversion
    breed_lower = breed_name.lower()
    
    # Handle parentheses - extract content and reorder
    if '(' in breed_name and ')' in breed_name:
        # e.g., "Retrievers (Labrador)" -> parts = ['retrievers ', 'labrador', '']
        parts = breed_lower.split('(')
        in_parens = parts[1].replace(')', '').strip()
        first_part = parts[0].strip()
        
        # Remove trailing 's' for singular form (but not 'ss')
        if first_part.endswith('s') and not first_part.endswith('ss'):
            first_part = first_part[:-1]
        
        # Format: "in_parens first_part" (e.g., "labrador retriever")
        folder_name = f"{in_parens} {first_part}"
    else:
        # No parentheses - just singularize
        folder_name = breed_lower
        
        # Remove trailing 's' for singular form (but not 'ss')
        if folder_name.endswith('s') and not folder_name.endswith('ss'):
            folder_name = folder_name[:-1]
    
    return folder_name.strip()


def get_breed_image_urls(breed_name, num_images=5):
    """
    Generate GitHub raw image URLs for a breed.
    
    Args:
        breed_name (str): The breed name from the dataset
        num_images (int): Number of image URLs to generate
    
    Returns:
        list: List of URLs to try in order
    
    Examples:
        get_breed_image_urls('Bulldogs', 5) ->
        [
            'https://raw.githubusercontent.com/.../bulldog/Image_1.jpg',
            'https://raw.githubusercontent.com/.../bulldog/Image_2.jpg',
            ...
        ]
    """
    folder_name = normalize_breed_name(breed_name)
    
    # URL encode properly: spaces -> %20, parentheses -> %28 %29, etc.
    folder_encoded = urllib.parse.quote(folder_name, safe='')
    
    base_url = "https://raw.githubusercontent.com/maartenvandenbroeck/Dog-Breeds-Dataset/master"
    
    urls = [
        f"{base_url}/{folder_encoded}/Image_{i}.jpg"
        for i in range(1, num_images + 1)
    ]
    
    return urls


def test_breed_mappings(breeds=None):
    """
    Test breed name normalization with provided breeds.
    
    Args:
        breeds (list): List of breed names to test
    """
    if breeds is None:
        breeds = [
            'Retrievers (Labrador)',
            'French Bulldogs',
            'German Shepherd Dogs',
            'Bulldogs',
            'Bichons Frises',
            'Afghan Hounds',
        ]
    
    print("=" * 80)
    print("🔍 BREED NAME MAPPING TEST")
    print("=" * 80)
    
    for breed in breeds:
        folder = normalize_breed_name(breed)
        urls = get_breed_image_urls(breed, 3)
        
        print(f"\n✅ {breed}")
        print(f"   → Folder: {folder}")
        print(f"   → URLs:")
        for url in urls:
            print(f"      {url}")
    
    print("\n" + "=" * 80)


if __name__ == '__main__':
    test_breed_mappings()
