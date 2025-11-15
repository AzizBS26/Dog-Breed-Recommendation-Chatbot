# 🐕 Dog Breed Recommendation Chatbot

An intelligent web-based chatbot system that recommends dog breeds based on user preferences using NLP and machine learning. Features real dog images from GitHub and a beautiful ChatGPT-like interface.

## ✨ Features

- **💬 Interactive Web Chatbot**: ChatGPT-style interface for natural conversation
- **🎯 ML-Based Matching**: Cosine similarity matching between user preferences and breed traits
- **🖼️ Real Dog Images**: Fetches images from the maartenvandenbroeck/Dog-Breeds-Dataset GitHub repository
- **📱 Responsive Design**: 3-column layout with preferences, chat, and recommendations
- **⚙️ Configurable**: YAML-based configuration for easy customization
- **🎨 Beautiful UI**: Purple gradient theme with smooth animations
- **🔍 Full-Screen Image Viewer**: Click any image to view in lightbox modal
- **🐾 195+ Dog Breeds**: Comprehensive database of dog breed information

## 📁 Project Structure

```
Dog-Breed-Recommendation-Chatbot/
├── app_flask.py                     # Flask REST API server
├── main.py                          # CLI entry point
├── requirements.txt                 # Python dependencies
├── config/
│   └── config.yaml                 # Application configuration
├── data/
│   ├── breed_traits.csv           # Breed trait data (7 traits)
│   └── trait_description.csv      # Trait descriptions
├── logs/                           # Application logs
├── src/
│   ├── models/
│   │   ├── chatbot.py             # DogBreedChatbot NLP engine
│   │   └── matching_engine.py     # BreedMatchingEngine (cosine similarity)
│   └── utils/
│       ├── breed_mapper.py        # GitHub folder name mapping
│       ├── constants.py           # Constants and breed mappings
│       ├── config_loader.py       # YAML config loading
│       ├── data_processor.py      # Data loading and processing
│       ├── helpers.py             # Utility functions
│       └── logger.py              # Logging setup
├── templates/
│   └── index.html                 # ChatGPT-like web interface
└── static/                        # Static assets (CSS, JS, images)
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Virtual environment (recommended)

### Installation

1. **Clone/Extract the project**
```bash
cd Dog-Breed-Recommendation-Chatbot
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

## 💻 Usage

### Web Interface (Recommended)

**Start the Flask server:**
```bash
python app_flask.py
```

The server runs on `http://localhost:5000`

**Access the interface:**
- Open your browser and go to `http://localhost:5000`
- Tell the chatbot about your lifestyle and preferences
- Type `recommend` when you're ready for dog breed suggestions
- Click any image or breed name to view in full-screen

### CLI Interface

**Start the interactive chatbot:**
```bash
python main.py
```

**Commands:**
```
Type your message: Tell me about your lifestyle
recommend         - Get top 3 breed recommendations
reset            - Reset preferences and start over
quit             - Exit the application
```

## 🎯 How It Works

1. **Preference Extraction**: The chatbot analyzes your messages using NLP to extract preferences across 7 traits:
   - Energy Level
   - Affectionate With Family
   - Good With Young Children
   - Good With Other Dogs
   - Openness To Strangers
   - Trainability Level
   - Shedding Level

2. **Breed Matching**: Uses cosine similarity to find the best matching breeds based on your preferences

3. **Image Retrieval**: Automatically fetches real dog images from GitHub for each recommendation

4. **Display**: Shows breed information and images in a beautiful web interface

## 🔧 Key Components

### BreedMatchingEngine (`src/models/matching_engine.py`)
- Calculates cosine similarity between preferences and breeds
- Returns ranked recommendations with match percentages
- Handles preference vector creation and normalization

### DogBreedChatbot (`src/models/chatbot.py`)
- Extracts preferences from natural language using keyword matching
- Maintains conversation context
- Generates contextual responses
- Integrates with BreedMatchingEngine

### BreedMapper (`src/utils/breed_mapper.py`)
- Maps dataset breed names to GitHub folder names
- Handles non-breaking space issues in breed names
- Generates correct GitHub image URLs with proper encoding
- Contains explicit mappings for special breed cases

### Flask API (`app_flask.py`)
Provides REST endpoints:
- `GET /` - Web interface
- `POST /api/chat` - Chat message handling
- `POST /api/recommend` - Get recommendations
- `GET /api/breed/<name>` - Get breed images
- `GET /api/breeds` - List all breeds
- `GET /api/preferences` - Get current preferences
- `POST /api/reset` - Reset preferences

## 📋 Configuration

Edit `config/config.yaml`:

```yaml
selected_breeds:
  - "Golden Retrievers"
  - "Bichons Frises"
  - "French Bulldogs"
  # ... all 195 breeds

trait_columns:
  - "Energy Level"
  - "Affectionate With Family"
  - "Good With Young Children"
  - "Good With Other Dogs"
  - "Openness To Strangers"
  - "Trainability Level"
  - "Shedding Level"

recommendations:
  top_k: 3
  similarity_metric: "cosine"
```

## 🐕 Breed Database

The system includes data for **195 dog breeds** with:
- Trait ratings (1-5 scale) for 7 characteristics
- Trait descriptions and explanations
- Real images from GitHub repository
- Match percentages with user preferences

## 🖼️ Image Sources

Images are fetched from the [maartenvandenbroeck/Dog-Breeds-Dataset](https://github.com/maartenvandenbroeck/Dog-Breeds-Dataset) GitHub repository with:
- Automatic folder name mapping (handles naming inconsistencies)
- Support for non-breaking spaces in breed names
- Fallback to alternative naming patterns if primary fails
- Up to 5 image attempts per breed

## 📊 Data Sources

- **breed_traits.csv**: 195 dog breeds with 7 trait ratings
- **trait_description.csv**: Detailed descriptions of each trait
- **GitHub Images**: Real dog breed photos from maartenvandenbroeck repository

## 🔧 Development

### Adding New Breeds

1. Add breed to `config/config.yaml` under `selected_breeds`
2. If GitHub folder name differs from dataset name, add mapping to `src/utils/constants.py`:
   ```python
   BREED_FOLDER_MAP = {
       'Your Breed Name': 'github_folder_name dog'
   }
   ```

### Modifying Traits

1. Update `data/breed_traits.csv` with new trait columns
2. Update `trait_columns` in `config/config.yaml`
3. Add trait keywords to `src/models/chatbot.py` TRAIT_KEYWORDS mapping

### Styling

The web interface uses CSS in `templates/index.html`:
- **Color Scheme**: Purple gradient (#667eea → #764ba2)
- **Layout**: CSS Grid for 3-column responsive design
- **Animations**: Smooth fade-in and slide-up effects
- **Modal**: Full-screen lightbox for image viewing

## 🐛 Troubleshooting

**Flask server won't start?**
```bash
# Check if port 5000 is already in use
# Change port in app_flask.py: app.run(debug=True, port=5001)
```

**Images not loading?**
```bash
# Check browser console (F12) for network errors
# Verify breed mapping in constants.py
# Check GitHub repository for correct folder names
```

**Chat not responding?**
```bash
# Restart Flask server
# Check Flask console for error messages
# Verify API endpoints are working: curl http://localhost:5000/api/breeds
```

**Import errors?**
```bash
pip install -r requirements.txt --upgrade
```

## 📦 Dependencies

### Core
- **flask**: Web framework
- **pandas/numpy**: Data manipulation
- **scikit-learn**: Cosine similarity matching
- **PyYAML**: Configuration files
- **requests**: HTTP requests for GitHub

### Optional
- **Flask-CORS**: Cross-origin requests (if needed)

See `requirements.txt` for complete list with versions.

## 📝 Logging

All operations are logged to `logs/app.log`:
- Console: INFO level and above
- File: All levels (DEBUG and above)
- Include timestamp, level, and module information

## 🎯 Future Enhancements

- [ ] User accounts and preference history
- [ ] Advanced filtering options
- [ ] Breed comparison tool
- [ ] Detailed breed profile pages
- [ ] Multiple language support
- [ ] Image gallery per breed
- [ ] Share recommendations feature

## 📄 License

This is a competition project. All rights reserved.

## 👨‍💻 Author

**AzizBS26**  
Date: 2025-11-15

## 🎨 Web Interface Features

### Layout
- **Left Sidebar**: User preferences and statistics
- **Center**: Chat conversation area
- **Right Panel**: Top 3 breed recommendations with images

### Interactions
- 💬 **Chat**: Natural conversation to discuss preferences
- 🖼️ **Image Viewer**: Click images or breed names for full-screen view
- 🎯 **Recommendations**: Real-time breed matching with match percentages
- ↻ **Reset**: Clear preferences and start fresh

## 🙏 Acknowledgments

- maartenvandenbroeck for the Dog Breed Dataset (GitHub)
- FCI Breed Dataset
- Open source community
