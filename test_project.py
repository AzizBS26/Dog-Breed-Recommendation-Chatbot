"""
Simple test script to verify the project structure and basic functionality
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.utils.logger import setup_logger
from src.utils.config_loader import load_config
from src.utils.constants import TRAIT_MAPPING

logger = setup_logger(__name__, "./logs/test.log")


def test_imports():
    """Test if all modules can be imported"""
    print("\n" + "="*70)
    print("Testing Imports...")
    print("="*70)
    
    try:
        from src.utils.constants import TRAIT_MAPPING
        print("✅ Constants imported")
        
        from src.utils.config_loader import load_config
        print("✅ Config loader imported")
        
        from src.utils.data_processor import DataProcessor
        print("✅ Data processor imported")
        
        from src.models.matching_engine import BreedMatchingEngine
        print("✅ Matching engine imported")
        
        from src.models.chatbot import DogBreedChatbot
        print("✅ Chatbot imported")
        
        from src.utils.visualization import VisualizationEngine
        print("✅ Visualization engine imported")
        
        print("\n✅ All imports successful!")
        return True
        
    except ImportError as e:
        print(f"\n❌ Import error: {str(e)}")
        return False


def test_config():
    """Test configuration loading"""
    print("\n" + "="*70)
    print("Testing Configuration...")
    print("="*70)
    
    try:
        config = load_config('./config/config.yaml')
        
        print(f"✅ Config loaded")
        print(f"   - Breeds: {len(config.get('selected_breeds', []))}")
        print(f"   - Recommendations top_k: {config.get('recommendations', {}).get('top_k', 'N/A')}")
        print(f"   - Image size: {config.get('images', {}).get('width', 'N/A')}")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Config error: {str(e)}")
        return False


def test_constants():
    """Test constants"""
    print("\n" + "="*70)
    print("Testing Constants...")
    print("="*70)
    
    try:
        print(f"✅ Trait mapping keywords: {len(TRAIT_MAPPING)}")
        print(f"   Sample: {list(TRAIT_MAPPING.items())[:3]}")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Constants error: {str(e)}")
        return False


def main():
    """Run all tests"""
    print("\n" + "="*70)
    print("🧪 DOG BREED CHATBOT - PROJECT STRUCTURE TEST")
    print("="*70)
    
    tests = [
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Constants", test_constants),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            logger.error(f"Test failed: {test_name} - {str(e)}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*70)
    print("Test Summary")
    print("="*70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✅ All tests passed! Project is ready to use.")
        return 0
    else:
        print(f"\n❌ {total - passed} test(s) failed. Please check the errors above.")
        return 1


if __name__ == '__main__':
    sys.exit(main())
