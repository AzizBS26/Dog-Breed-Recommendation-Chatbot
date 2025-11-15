"""
Test GitHub breed folder names to find the correct naming convention
"""

import requests
import urllib.parse
from itertools import product

BASE_URL = "https://raw.githubusercontent.com/maartenvandenbroeck/Dog-Breeds-Dataset/master"

# Breeds to test
BREEDS_TO_TEST = [
    ('bichon frise', ['Bichons Frises']),
    ('cocker spaniel', ['Spaniels (Cocker)']),
    ('soft coated wheaten terrier', ['Soft Coated Wheaten Terriers']),
    ('cocker spaniel dog', ['Spaniels (Cocker)']),
    ('soft coated wheaten terrier dog', ['Soft Coated Wheaten Terriers']),
]

# Alternative folder name patterns to try
PATTERNS = [
    lambda x: x,  # As-is
    lambda x: x + ' dog',  # Add ' dog'
    lambda x: x.replace(' ', '_'),  # Underscores
    lambda x: x.replace(' ', '-'),  # Dashes
    lambda x: x.title(),  # Title case
    lambda x: x.upper(),  # All caps
]

def test_folder_exists(folder_name):
    """Test if a folder exists in GitHub"""
    encoded = urllib.parse.quote(folder_name, safe='')
    url = f"{BASE_URL}/{encoded}/Image_1.jpg"
    
    try:
        response = requests.head(url, timeout=5)
        return response.status_code == 200, url
    except:
        return False, url

def find_correct_folder(breed_name, alternatives):
    """Find the correct GitHub folder name for a breed"""
    
    print(f"\n{'='*80}")
    print(f"🔍 Testing: {breed_name}")
    print(f"{'='*80}")
    
    # Test main name first
    exists, url = test_folder_exists(breed_name)
    if exists:
        print(f"✓ FOUND: {breed_name}")
        print(f"  URL: {url}")
        return breed_name
    
    print(f"✗ NOT FOUND: {breed_name}")
    
    # Try patterns
    print(f"\nTrying alternative patterns...\n")
    for pattern in PATTERNS:
        test_name = pattern(breed_name)
        if test_name == breed_name:
            continue  # Skip if same as original
        
        exists, url = test_folder_exists(test_name)
        print(f"  {'✓' if exists else '✗'} {test_name:<40} {url[-50:]}")
        
        if exists:
            print(f"\n✅ FOUND CORRECT FOLDER: {test_name}")
            return test_name
    
    print(f"\n❌ Could not find folder for: {breed_name}")
    return None

# Run tests
print("\n" + "="*80)
print("🐕 GITHUB BREED FOLDER NAME DETECTION")
print("="*80)

results = {}
for folder_name, dataset_names in BREEDS_TO_TEST:
    correct_folder = find_correct_folder(folder_name, dataset_names)
    if correct_folder:
        results[dataset_names[0]] = correct_folder

# Print summary
print(f"\n\n{'='*80}")
print("📝 MAPPING UPDATE NEEDED:")
print(f"{'='*80}\n")

for dataset_name, github_folder in results.items():
    print(f"'{dataset_name}': '{github_folder}',")

print("\n" + "="*80)
