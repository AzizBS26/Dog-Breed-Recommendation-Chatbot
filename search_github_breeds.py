"""
Search GitHub repository for all available breed folders
"""

import requests
import re
import sys

# Fix encoding for Windows console
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

# Get the GitHub API to list all directories in the repo
GITHUB_API_URL = "https://api.github.com/repos/maartenvandenbroeck/Dog-Breeds-Dataset/contents"

def get_github_folders():
    """Get all folder names from GitHub repository"""
    try:
        response = requests.get(GITHUB_API_URL, timeout=10)
        if response.status_code == 200:
            items = response.json()
            folders = [item['name'] for item in items if item['type'] == 'dir']
            return sorted(folders)
        else:
            print(f"Error: Status {response.status_code}")
            return []
    except Exception as e:
        print(f"Error: {e}")
        return []

def search_breed(breed_keywords):
    """Search for breed folders by keywords"""
    folders = get_github_folders()
    
    if not folders:
        print("Could not fetch folder list from GitHub")
        return []
    
    matches = []
    keywords_lower = [k.lower() for k in breed_keywords]
    
    for folder in folders:
        folder_lower = folder.lower()
        # Check if any keyword matches
        if any(keyword in folder_lower for keyword in keywords_lower):
            matches.append(folder)
    
    return matches

# Search for the problematic breeds
print("="*80)
print("[SEARCHING GITHUB FOR BREED FOLDERS]")
print("="*80)

search_terms = [
    (['cocker', 'spaniel'], 'Cocker Spaniel variants'),
    (['soft', 'wheaten', 'terrier'], 'Soft Coated Wheaten Terrier variants'),
    (['spaniel'], 'All Spaniel variants'),
    (['wheaten', 'terrier'], 'Wheaten Terrier variants'),
]

for keywords, description in search_terms:
    print(f"\n[Searching for: {description}]")
    print(f"   Keywords: {keywords}")
    results = search_breed(keywords)
    
    if results:
        print(f"   Found: {len(results)} match(es)")
        for folder in results:
            print(f"     OK: {folder}")
    else:
        print(f"   NOT FOUND: No matches")

# List all folders containing 'dog' suffix
print("\n" + "="*80)
print("[ALL FOLDERS WITH ' dog' SUFFIX]")
print("="*80)
folders = get_github_folders()
dog_folders = [f for f in folders if ' dog' in f.lower()]
print(f"\nTotal folders with ' dog' suffix: {len(dog_folders)}")
for folder in sorted(dog_folders):
    print(f"  - {folder}")
