"""
Image utilities for Pokemon dashboard.

Handles image loading, path resolution, and name normalization.
"""

import re
from pathlib import Path
from PIL import Image
import io


class ImageResolver:
    """Resolves and loads Pokemon images from the data directory."""
    
    def __init__(self, image_dir: str = None):
        """
        Initialize image resolver.
        
        Args:
            image_dir: Path to the directory containing Pokemon images.
                      If None, auto-detects the path.
        """
        if image_dir is None:
            # Auto-detect image directory path
            candidates = [
                Path("data/images"),  # From current directory
                Path(__file__).parent.parent.parent / "data" / "images",  # From specs/001-pokedex-dashboard
            ]
            
            for candidate in candidates:
                if candidate.exists():
                    image_dir = str(candidate)
                    break
            
            if image_dir is None:
                image_dir = "data/images"  # Fall back to default
        
        self.image_dir = Path(image_dir)
        self._image_cache = {}
    
    @staticmethod
    def normalize_name(pokemon_name: str) -> str:
        """
        Normalize Pokemon name to match image filename format.
        
        Converts to lowercase and handles special cases:
        - Removes spaces and special characters
        - Handles forms like "Nidoran♀" -> "nidoran-f"
        - Handles "Mr. Mime" -> "mr-mime"
        - Handles "Type: Null" -> "type-null"
        
        Args:
            pokemon_name: Original Pokemon name
            
        Returns:
            Normalized name suitable for file lookup
        """
        # Convert to lowercase
        normalized = pokemon_name.lower()
        
        # Handle special characters
        normalized = normalized.replace("♀", "-f")
        normalized = normalized.replace("♂", "-m")
        normalized = normalized.replace(".", "")
        normalized = normalized.replace(" ", "-")
        
        # Remove any remaining non-alphanumeric except hyphens
        normalized = re.sub(r'[^a-z0-9\-]', '', normalized)
        
        # Clean up multiple hyphens
        normalized = re.sub(r'-+', '-', normalized)
        normalized = normalized.strip('-')
        
        return normalized
    
    def get_image_path(self, pokemon_name: str) -> Path:
        """
        Get the path to a Pokemon image file.
        
        Checks for multiple image formats (.png, .jpg, .gif).
        
        Args:
            pokemon_name: Name of the Pokemon
            
        Returns:
            Path object if found, None if not found
        """
        normalized = self.normalize_name(pokemon_name)
        
        # Try common image formats
        for ext in ['.png', '.jpg', '.jpeg', '.gif']:
            path = self.image_dir / f"{normalized}{ext}"
            if path.exists():
                return path
        
        return None
    
    def load_image(self, pokemon_name: str) -> Image.Image:
        """
        Load a Pokemon image.
        
        Returns None if image not found or fails to load.
        
        Args:
            pokemon_name: Name of the Pokemon
            
        Returns:
            PIL Image object or None if not found/failed to load
        """
        # Check cache first
        if pokemon_name in self._image_cache:
            return self._image_cache[pokemon_name]
        
        image_path = self.get_image_path(pokemon_name)
        if image_path is None:
            return None
        
        try:
            image = Image.open(image_path)
            # Cache the loaded image
            self._image_cache[pokemon_name] = image
            return image
        except Exception as e:
            print(f"Failed to load image for {pokemon_name}: {e}")
            return None
    
    def has_image(self, pokemon_name: str) -> bool:
        """
        Check if an image exists for a Pokemon.
        
        Args:
            pokemon_name: Name of the Pokemon
            
        Returns:
            True if image exists, False otherwise
        """
        return self.get_image_path(pokemon_name) is not None
    
    def get_available_images(self) -> list:
        """
        Get list of all available Pokemon images.
        
        Returns:
            List of Pokemon names that have images
        """
        if not self.image_dir.exists():
            return []
        
        available = set()
        for image_file in self.image_dir.glob('*.*'):
            if image_file.is_file() and image_file.suffix.lower() in ['.png', '.jpg', '.jpeg', '.gif']:
                # Extract base name without extension
                base_name = image_file.stem
                available.add(base_name)
        
        return sorted(list(available))
