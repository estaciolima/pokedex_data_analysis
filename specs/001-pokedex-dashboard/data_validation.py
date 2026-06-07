"""
Data validation utilities for Pokemon dataset reproducibility.

Ensures data integrity and reproducibility from raw sources.
"""

from data_loader import PokemonDataLoader
from image_utils import ImageResolver


class DataValidator:
    """Validates Pokemon dataset integrity and completeness."""
    
    def __init__(self):
        """Initialize validator with data loader and image resolver."""
        self.loader = PokemonDataLoader()
        self.image_resolver = ImageResolver()
    
    def validate_csv_integrity(self) -> dict:
        """
        Validate CSV file structure and content.
        
        Returns:
            Dictionary with validation results
        """
        results = {
            'valid': True,
            'errors': [],
            'warnings': []
        }
        
        try:
            df = self.loader.get_all_pokemon()
            
            # Check row count
            if len(df) == 0:
                results['valid'] = False
                results['errors'].append("CSV is empty")
            
            # Check for duplicate names
            duplicates = df[df.duplicated(subset=['Name'], keep=False)]['Name'].unique()
            if len(duplicates) > 0:
                results['warnings'].append(f"Found duplicate Pokemon names: {list(duplicates)}")
            
            # Check for missing values in critical columns
            critical = ['Name', 'Type 1', 'HP', 'Attack', 'Defense', 'Speed', 'Total']
            for col in critical:
                missing = df[col].isnull().sum()
                if missing > 0:
                    results['valid'] = False
                    results['errors'].append(f"Missing {missing} values in column '{col}'")
            
            # Check stat ranges
            for stat in ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed', 'Total']:
                if (df[stat] < 0).any():
                    results['valid'] = False
                    results['errors'].append(f"Found negative values in stat '{stat}'")
        
        except Exception as e:
            results['valid'] = False
            results['errors'].append(f"Failed to load/validate CSV: {e}")
        
        return results
    
    def validate_pokemon(self, pokemon_name: str) -> dict:
        """
        Validate a specific Pokemon's data.
        
        Args:
            pokemon_name: Name of Pokemon to validate
            
        Returns:
            Dictionary with validation results
        """
        results = {
            'pokemon': pokemon_name,
            'valid': True,
            'errors': [],
            'warnings': []
        }
        
        pokemon = self.loader.get_pokemon_by_name(pokemon_name)
        
        if pokemon is None:
            results['valid'] = False
            results['errors'].append(f"Pokemon '{pokemon_name}' not found in dataset")
            return results
        
        # Validate stats are present and positive
        for stat in ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed', 'Total']:
            if stat not in pokemon or pokemon[stat] is None:
                results['valid'] = False
                results['errors'].append(f"Missing stat: {stat}")
            elif pokemon[stat] < 0:
                results['valid'] = False
                results['errors'].append(f"Negative value for stat {stat}: {pokemon[stat]}")
        
        # Check type is present
        if not pokemon.get('Type 1'):
            results['valid'] = False
            results['errors'].append("Missing Type 1")
        
        # Check image availability
        if not self.image_resolver.has_image(pokemon_name):
            results['warnings'].append(f"No image found for {pokemon_name}")
        
        return results
    
    def validate_image_coverage(self) -> dict:
        """
        Validate image availability for dataset Pokemon.
        
        Returns:
            Dictionary with coverage statistics
        """
        all_pokemon = self.loader.get_pokemon_names()
        available_images = self.image_resolver.get_available_images()
        
        missing_images = []
        for pokemon in all_pokemon:
            if not self.image_resolver.has_image(pokemon):
                missing_images.append(pokemon)
        
        coverage_pct = (len(all_pokemon) - len(missing_images)) / len(all_pokemon) * 100 if all_pokemon else 0
        
        return {
            'total_pokemon': len(all_pokemon),
            'available_images': len(available_images),
            'missing_images': len(missing_images),
            'coverage_percent': round(coverage_pct, 2),
            'missing_list': missing_images[:10]  # Show first 10 missing
        }
    
    def full_validation_report(self) -> dict:
        """
        Generate a complete validation report.
        
        Returns:
            Dictionary with all validation results
        """
        return {
            'csv_integrity': self.validate_csv_integrity(),
            'image_coverage': self.validate_image_coverage(),
            'dataset_stats': self.loader.get_dataset_stats(),
        }
