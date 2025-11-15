"""
Data processing module for loading and preparing breed data
"""

import pandas as pd
import numpy as np
import os
from pathlib import Path
from sklearn.preprocessing import MinMaxScaler
from typing import Tuple, Optional
from PIL import Image, ImageDraw
import random

from src.utils.logger import setup_logger

logger = setup_logger(__name__, "./logs/data_processor.log")


class DataProcessor:
    """Handle data loading, preparation, and image generation"""
    
    def __init__(self, random_seed: int = 42):
        """
        Initialize data processor
        
        Args:
            random_seed: Seed for reproducibility
        """
        self.random_seed = random_seed
        random.seed(random_seed)
        np.random.seed(random_seed)
        self.scaler = MinMaxScaler()
    
    def load_breed_data_from_url(self, url: str) -> Optional[pd.DataFrame]:
        """
        Load breed data from URL
        
        Args:
            url: URL to CSV file
            
        Returns:
            DataFrame or None if loading fails
        """
        try:
            df = pd.read_csv(url)
            logger.info(f"✅ Loaded data from URL: {len(df)} records")
            return df
        except Exception as e:
            logger.error(f"⚠️ Failed to load data from {url}: {str(e)}")
            return None
    
    def load_breed_data_from_file(self, file_path: str) -> Optional[pd.DataFrame]:
        """
        Load breed data from local file
        
        Args:
            file_path: Path to CSV file
            
        Returns:
            DataFrame or None if loading fails
        """
        try:
            if not Path(file_path).exists():
                logger.warning(f"File not found: {file_path}")
                return None
            
            df = pd.read_csv(file_path)
            logger.info(f"✅ Loaded data from file: {len(df)} records")
            return df
        except Exception as e:
            logger.error(f"⚠️ Failed to load data from {file_path}: {str(e)}")
            return None
    
    def normalize_traits(self, df_traits: pd.DataFrame, trait_columns: list) -> pd.DataFrame:
        """
        Normalize trait values to 0-1 scale
        
        Args:
            df_traits: DataFrame with trait data
            trait_columns: List of trait column names
            
        Returns:
            DataFrame with normalized traits
        """
        df_normalized = df_traits.copy()
        
        # Convert to numeric and handle missing values
        traits_numeric = df_traits[trait_columns].apply(
            pd.to_numeric, errors='coerce'
        ).fillna(0)
        
        # Normalize
        df_normalized[trait_columns] = self.scaler.fit_transform(traits_numeric)
        
        logger.info(f"✅ Normalized {len(trait_columns)} traits to 0-1 scale")
        return df_normalized
    
    def create_breed_image(self, breed_name: str, width: int = 224, 
                          height: int = 224, colors: list = None) -> Image.Image:
        """
        Create a synthetic breed image with breed name
        
        Args:
            breed_name: Name of the breed
            width: Image width
            height: Image height
            colors: List of RGB tuples for random color selection
            
        Returns:
            PIL Image object
        """
        if colors is None:
            colors = [(255, 200, 124), (139, 69, 19), (255, 255, 200)]
        
        color = random.choice(colors)
        img = Image.new('RGB', (width, height), color)
        draw = ImageDraw.Draw(img)
        
        # Add text
        text = breed_name
        bbox = draw.textbbox((0, 0), text)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        position = ((width - text_width) // 2, (height - text_height) // 2)
        
        draw.text(position, text, fill=(0, 0, 0))
        return img
    
    def generate_breed_images(self, breeds: list, output_dir: str, 
                            images_per_breed: int = 5) -> dict:
        """
        Generate synthetic images for selected breeds
        
        Args:
            breeds: List of breed names
            output_dir: Output directory path
            images_per_breed: Number of images per breed
            
        Returns:
            Dictionary mapping image paths to breed names
        """
        os.makedirs(output_dir, exist_ok=True)
        downloaded_images = {}
        colors = [(255, 200, 124), (139, 69, 19), (255, 255, 200), 
                  (105, 105, 105), (200, 150, 100), (200, 200, 200)]
        
        logger.info(f"Generating {len(breeds)} breeds × {images_per_breed} images...")
        
        for breed in breeds:
            breed_dir = os.path.join(
                output_dir, 
                breed.lower().replace(' ', '_').replace('(', '').replace(')', '')
            )
            os.makedirs(breed_dir, exist_ok=True)
            
            for img_num in range(1, images_per_breed + 1):
                img = self.create_breed_image(breed, colors=colors)
                img_path = os.path.join(
                    breed_dir, 
                    f"{breed.lower().replace(' ', '_')}_{img_num:02d}.jpg"
                )
                img.save(img_path)
                downloaded_images[img_path] = breed
        
        logger.info(f"✅ Generated {len(downloaded_images)} images")
        return downloaded_images
    
    def create_dataset_from_images(self, image_dict: dict, 
                                  selected_breeds: list) -> pd.DataFrame:
        """
        Create DataFrame from generated images
        
        Args:
            image_dict: Dictionary mapping image paths to breed names
            selected_breeds: List of selected breed names
            
        Returns:
            DataFrame with image data
        """
        data_list = []
        for img_path, breed in image_dict.items():
            data_list.append({
                'image_path': img_path,
                'breed': breed,
                'breed_id': selected_breeds.index(breed) if breed in selected_breeds else -1
            })
        
        df_data = pd.DataFrame(data_list)
        df_data = df_data.sample(frac=1, random_state=self.random_seed).reset_index(drop=True)
        
        logger.info(f"✅ Created dataset: {len(df_data)} images, {df_data['breed'].nunique()} breeds")
        return df_data
