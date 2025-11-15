"""
Visualization utilities for the chatbot
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from pathlib import Path
from PIL import Image
from typing import List, Tuple, Dict, Optional

from src.utils.logger import setup_logger

logger = setup_logger(__name__, "./logs/visualization.log")


class VisualizationEngine:
    """Create visualizations for breed analysis and recommendations"""
    
    def __init__(self, output_dir: str = "./output", dpi: int = 300):
        """
        Initialize visualization engine
        
        Args:
            output_dir: Directory to save visualizations
            dpi: DPI for saved images
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.dpi = dpi
        
        # Configure seaborn and matplotlib
        sns.set_style('whitegrid')
        plt.rcParams['figure.figsize'] = (14, 8)
        
        logger.info(f"✅ Visualization Engine initialized")
    
    def plot_breed_distribution(self, df_fci: pd.DataFrame, filename: str = "01_breed_distribution.png"):
        """
        Plot breed distribution by group and country
        
        Args:
            df_fci: FCI dataset with breed information
            filename: Output filename
        """
        fig, axes = plt.subplots(2, 1, figsize=(14, 10))
        
        # Breeds by group
        group_counts = df_fci['group'].value_counts().head(10)
        axes[0].barh(range(len(group_counts)), group_counts.values, color='steelblue')
        axes[0].set_yticks(range(len(group_counts)))
        axes[0].set_yticklabels(group_counts.index)
        axes[0].set_xlabel('Number of Breeds', fontsize=11, fontweight='bold')
        axes[0].set_title('Breeds by Group', fontsize=13, fontweight='bold')
        axes[0].grid(axis='x', alpha=0.3)
        
        # Top countries
        top_countries = df_fci['country'].value_counts().head(10)
        axes[1].bar(range(len(top_countries)), top_countries.values, color='coral')
        axes[1].set_xticks(range(len(top_countries)))
        axes[1].set_xticklabels(top_countries.index, rotation=45, ha='right')
        axes[1].set_ylabel('Number of Breeds', fontsize=11, fontweight='bold')
        axes[1].set_title('Top Countries', fontsize=13, fontweight='bold')
        axes[1].grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        filepath = self.output_dir / filename
        plt.savefig(filepath, dpi=self.dpi, bbox_inches='tight')
        plt.close()
        logger.info(f"✅ Saved: {filename}")
    
    def plot_class_distribution(self, df_data: pd.DataFrame, filename: str = "02_class_distribution.png"):
        """
        Plot class distribution in dataset
        
        Args:
            df_data: Dataset with image and breed information
            filename: Output filename
        """
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))
        
        class_dist = df_data['breed'].value_counts().sort_values(ascending=False)
        
        # Horizontal bar chart
        axes[0].barh(range(len(class_dist)), class_dist.values, color='steelblue')
        axes[0].set_yticks(range(len(class_dist)))
        axes[0].set_yticklabels(class_dist.index, fontsize=9)
        axes[0].set_xlabel('Number of Images', fontsize=11, fontweight='bold')
        axes[0].set_title('Class Distribution', fontsize=13, fontweight='bold')
        axes[0].grid(axis='x', alpha=0.3)
        
        # Pie chart
        axes[1].pie(class_dist.values, labels=class_dist.index, autopct='%1.1f%%', startangle=90)
        axes[1].set_title('Percentage Distribution', fontsize=13, fontweight='bold')
        
        plt.tight_layout()
        filepath = self.output_dir / filename
        plt.savefig(filepath, dpi=self.dpi, bbox_inches='tight')
        plt.close()
        logger.info(f"✅ Saved: {filename}")
    
    def plot_sample_images(self, df_data: pd.DataFrame, breeds: List[str], 
                          filename: str = "03_sample_images.png"):
        """
        Plot sample images for each breed
        
        Args:
            df_data: Dataset with image paths
            breeds: List of breed names
            filename: Output filename
        """
        n_breeds = len(breeds)
        rows = (n_breeds + 4) // 5  # 5 breeds per row
        
        fig, axes = plt.subplots(rows, 5, figsize=(16, rows * 3))
        if n_breeds <= 5:
            axes = axes.reshape(-1)
        else:
            axes = axes.flatten()
        
        for idx, breed in enumerate(breeds):
            breed_images = df_data[df_data['breed'] == breed]['image_path'].values
            
            if len(breed_images) > 0:
                try:
                    img = Image.open(breed_images[0])
                    axes[idx].imshow(img)
                    axes[idx].set_title(f"{breed} ({len(breed_images)} images)", 
                                       fontsize=9, fontweight='bold')
                    axes[idx].axis('off')
                except Exception as e:
                    logger.warning(f"Could not load image for {breed}: {str(e)}")
                    axes[idx].text(0.5, 0.5, 'Error', ha='center', va='center')
                    axes[idx].axis('off')
            else:
                axes[idx].axis('off')
        
        # Hide unused subplots
        for idx in range(n_breeds, len(axes)):
            axes[idx].axis('off')
        
        plt.tight_layout()
        filepath = self.output_dir / filename
        plt.savefig(filepath, dpi=self.dpi, bbox_inches='tight')
        plt.close()
        logger.info(f"✅ Saved: {filename}")
    
    def plot_recommendations(self, df_data: pd.DataFrame, 
                            recommendations: List[Tuple[str, float]],
                            filename: str = "04_recommended_breeds.png"):
        """
        Plot recommended breeds with images
        
        Args:
            df_data: Dataset with image paths
            recommendations: List of (breed_name, match_score) tuples
            filename: Output filename
        """
        n_recs = len(recommendations)
        fig, axes = plt.subplots(1, min(3, n_recs), figsize=(15, 5))
        
        if n_recs == 1:
            axes = [axes]
        
        for idx, (breed_name, score) in enumerate(recommendations):
            if df_data is not None and len(df_data) > 0:
                breed_images = df_data[df_data['breed'] == breed_name]['image_path'].values
            else:
                breed_images = []
            
            if len(breed_images) > 0:
                try:
                    img = Image.open(breed_images[0])
                    axes[idx].imshow(img)
                except Exception as e:
                    logger.warning(f"Could not load image for {breed_name}: {str(e)}")
                    axes[idx].text(0.5, 0.5, breed_name, ha='center', va='center')
            else:
                axes[idx].text(0.5, 0.5, breed_name, ha='center', va='center', fontsize=12, fontweight='bold')
            
            title = f"{breed_name}\n{round(score*100, 1)}% Match"
            axes[idx].set_title(title, fontsize=12, fontweight='bold', color='green')
            axes[idx].axis('off')
        
        plt.tight_layout()
        filepath = self.output_dir / filename
        plt.savefig(filepath, dpi=self.dpi, bbox_inches='tight')
        plt.close()
        logger.info(f"✅ Saved: {filename}")
    
    def plot_traits_comparison(self, engine, recommendations: List[Tuple[str, float]], 
                              filename: str = "05_traits_comparison.png"):
        """
        Plot trait comparison for recommended breeds
        
        Args:
            engine: BreedMatchingEngine instance
            recommendations: List of (breed_name, match_score) tuples
            filename: Output filename
        """
        n_recs = len(recommendations)
        fig, axes = plt.subplots(1, min(3, n_recs), figsize=(18, 5))
        
        if n_recs == 1:
            axes = [axes]
        
        trait_cols = engine.trait_cols[:8]  # First 8 traits
        
        for idx, (breed_name, _) in enumerate(recommendations):
            traits = engine.get_breed_traits(breed_name)
            trait_values = [traits.get(t, 0) for t in trait_cols]
            
            # Shorten trait names
            short_names = [t.replace(' Level', '').replace(' With ', '').replace(' Nature', '')
                          .replace(' Frequency', '') for t in trait_cols]
            
            axes[idx].barh(range(len(trait_cols)), trait_values, color='steelblue')
            axes[idx].set_yticks(range(len(trait_cols)))
            axes[idx].set_yticklabels(short_names, fontsize=8)
            axes[idx].set_xlabel('Score', fontweight='bold')
            axes[idx].set_title(breed_name, fontweight='bold')
            axes[idx].set_xlim([0, 1])
            axes[idx].grid(axis='x', alpha=0.3)
        
        plt.tight_layout()
        filepath = self.output_dir / filename
        plt.savefig(filepath, dpi=self.dpi, bbox_inches='tight')
        plt.close()
        logger.info(f"✅ Saved: {filename}")
