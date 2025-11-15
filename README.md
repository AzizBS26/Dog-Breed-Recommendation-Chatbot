# 🐕 Dog Breed Recommendation Chatbot

An intelligent chatbot system that recommends dog breeds based on user preferences using NLP and machine learning.

## ✨ Features

- **🤖 Interactive Chatbot**: Natural language conversation to understand user preferences
- **📊 ML-Based Matching**: Cosine similarity matching between user preferences and breed traits
- **🖼️ Breed Analysis**: Comprehensive breed information and trait comparison
- **📈 Data Visualization**: Beautiful charts and visualizations of breed data
- **⚙️ Configurable**: YAML-based configuration for easy customization
- **🎯 Modular Architecture**: Clean separation of concerns with dedicated modules

## 📁 Project Structure

```
My-Dog-Recommandation/
├── main.py                          # CLI entry point
├── requirements.txt                 # Python dependencies
├── config/
│   └── config.yaml                 # Application configuration
├── data/
│   ├── breed_traits.csv           # Breed trait data
│   └── trait_description.csv      # Trait descriptions
├── logs/                           # Application logs
├── output/                         # Generated visualizations
└── src/
    ├── __init__.py
    ├── models/
    │   ├── __init__.py
    │   ├── chatbot.py             # DogBreedChatbot class
    │   └── matching_engine.py     # BreedMatchingEngine class
    └── utils/
        ├── __init__.py
        ├── constants.py           # Constants and configurations
        ├── logger.py              # Logging setup
        ├── config_loader.py       # YAML config loading
        ├── data_processor.py      # Data loading and processing
        ├── visualization.py       # Visualization engine
        └── helpers.py             # Utility functions
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Virtual environment (recommended)

### Installation

1. **Clone/Extract the project**
```bash
cd My-Dog-Recommandation
```

2. **Create and activate virtual environment**
```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 💬 Usage

### Interactive Mode (Default)
```bash
python main.py
```

This starts an interactive conversation:
```
👤 You: I have young children and need an affectionate dog
🤖 Bot: Great! I noted your interest in affectionate with family. Tell me more!

Type 'recommend' to get recommendations
Type 'reset' to start over
Type 'quit' to exit
```

### Demo Mode
```bash
python main.py --mode demo
```

Runs a predefined demo conversation with recommendations.

### Generate Synthetic Images
```bash
python main.py --generate-images
```

Creates synthetic breed images for demonstration.

### Custom Configuration
```bash
python main.py --config ./custom_config.yaml
```

## 📊 Key Classes

### BreedMatchingEngine
Matches user preferences to dog breeds using cosine similarity.

```python
from src.models.matching_engine import BreedMatchingEngine

engine = BreedMatchingEngine(df_traits)
preferences = {'Energy Level': 4, 'Affectionate With Family': 5}
pref_vector = engine.create_preference_vector(preferences)
matches = engine.find_matches(pref_vector, top_k=3)
```

### DogBreedChatbot
Intelligent chatbot that extracts preferences from natural language.

```python
from src.models.chatbot import DogBreedChatbot

chatbot = DogBreedChatbot(matching_engine)
response = chatbot.generate_response("I love active dogs with high energy")
recommendations = chatbot.get_recommendations(top_k=3)
```

### DataProcessor
Handles data loading, normalization, and image generation.

```python
from src.utils.data_processor import DataProcessor

processor = DataProcessor()
df_traits = processor.load_breed_data_from_file('./data/breed_traits.csv')
df_normalized = processor.normalize_traits(df_traits, trait_cols)
```

### VisualizationEngine
Creates publication-quality visualizations.

```python
from src.utils.visualization import VisualizationEngine

viz = VisualizationEngine()
viz.plot_breed_distribution(df_fci)
viz.plot_recommendations(df_data, recommendations)
```

## 🎯 Trait Mapping

The chatbot maps keywords to breed traits:
- **Energy**: Energy Level
- **Active/Playful**: Playfulness Level
- **Affectionate/Loving/Family**: Affectionate With Family
- **Child/Children**: Good With Young Children
- **Social/Friendly**: Openness To Strangers
- **Dog**: Good With Other Dogs
- **Train/Smart**: Trainability Level
- **Groom/Shed**: Shedding Level
- **Guard/Protect**: Watchdog/Protective Nature
- And more...

## 📋 Configuration

Edit `config/config.yaml` to customize:

```yaml
selected_breeds:
  - "Golden Retrievers"
  - "French Bulldogs"
  # ... more breeds

recommendations:
  top_k: 3
  similarity_metric: "cosine"

images:
  width: 224
  height: 224
  images_per_breed: 5
```

## 📊 Output

The application generates:
- `01_breed_distribution.png` - Breed distribution analysis
- `02_class_distribution.png` - Class distribution charts
- `03_sample_images.png` - Sample breed images
- `04_recommended_breeds.png` - Recommended breeds with images
- `05_traits_comparison.png` - Trait comparison charts
- `app.log` - Application logs

## 🔧 Development

### Project Dependencies
- **numpy/pandas**: Data manipulation
- **scikit-learn**: Similarity metrics and preprocessing
- **matplotlib/seaborn**: Visualization
- **PIL**: Image processing
- **PyYAML**: Configuration files
- **TensorFlow/Keras**: ML capabilities (optional)
- **Flask**: Web interface (optional)

### Adding New Features
1. Create new modules in appropriate subdirectories
2. Follow the existing module structure
3. Use the logger setup from `src.utils.logger`
4. Update configuration in `config/config.yaml`

## 📝 Logging

All components use the centralized logging system:
- Console output: INFO level and above
- File output: All levels (DEBUG and above)
- Logs stored in `logs/` directory

## 🐛 Troubleshooting

**Import errors?**
```bash
pip install -r requirements.txt --upgrade
```

**Config file not found?**
Make sure to run from the project root directory.

**No data loaded?**
Check that breed data files exist in `./data/` or internet connection is available.

## 📄 License

This is a competition project. All rights reserved.

## 👨‍💻 Author

**AzizBS26**  
Date: 2025-11-15

## 🙏 Acknowledgments

- FCI Breed Dataset
- Open source community for excellent libraries
