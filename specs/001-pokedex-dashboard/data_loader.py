"""
Data loader module for Pokemon dataset.

Handles loading and parsing of Pokemon.csv with validation and error handling.
"""

import pandas as pd
from pathlib import Path


class PokemonDataLoader:
    """Loads and manages Pokemon dataset from CSV."""
    
    REQUIRED_COLUMNS = {
        '#', 'Name', 'Type 1', 'Type 2', 'Total', 
        'HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 
        'Speed', 'Generation', 'Legendary'
    }
    
    STAT_COLUMNS = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed', 'Total']
    
    def __init__(self, csv_path: str = None):
        """
        Initialize the data loader.
        
        Args:
            csv_path: Path to the Pokemon CSV file. If None, searches for it.
        """
        if csv_path is None:
            # Auto-detect CSV path by searching up from current location
            current = Path(__file__).parent
            candidates = [
                Path("data/Pokemon.csv"),  # From current directory
                current / ".." / ".." / "data" / "Pokemon.csv",  # From specs/001-pokedex-dashboard
                Path(__file__).parent.parent.parent / "data" / "Pokemon.csv",  # Absolute resolution
            ]
            
            for candidate in candidates:
                resolved = candidate.resolve()
                if resolved.exists():
                    csv_path = str(resolved)
                    break
            
            if csv_path is None:
                csv_path = "data/Pokemon.csv"  # Fall back to default
        
        self.csv_path = Path(csv_path)
        self._df = None
    
    @property
    def df(self) -> pd.DataFrame:
        """Load and cache the DataFrame on first access."""
        if self._df is None:
            self._df = self._load_data()
        return self._df
    
    def _load_data(self) -> pd.DataFrame:
        """Load CSV and validate structure."""
        if not self.csv_path.exists():
            raise FileNotFoundError(f"Pokemon CSV not found at {self.csv_path}")
        
        try:
            df = pd.read_csv(self.csv_path)
        except Exception as e:
            raise ValueError(f"Failed to read CSV: {e}")
        
        # Validate required columns
        missing_cols = self.REQUIRED_COLUMNS - set(df.columns)
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        # Check for missing values in critical columns
        critical_cols = ['Name', 'Type 1', 'HP', 'Attack', 'Defense', 'Speed', 'Total']
        missing_critical = df[critical_cols].isnull().sum()
        if missing_critical.any():
            missing_info = missing_critical[missing_critical > 0]
            raise ValueError(f"Missing values in critical columns:\n{missing_info}")
        
        return df
    
    def get_all_pokemon(self) -> pd.DataFrame:
        """Get all Pokemon records."""
        return self.df.copy()
    
    def get_pokemon_by_name(self, name: str) -> dict:
        """
        Get a single Pokemon by exact name match.
        
        Args:
            name: Pokemon name to search for
            
        Returns:
            Dictionary with Pokemon data, or None if not found
        """
        matches = self.df[self.df['Name'].str.lower() == name.lower()]
        if matches.empty:
            return None
        return matches.iloc[0].to_dict()
    
    def get_pokemon_names(self) -> list:
        """Get sorted list of all Pokemon names."""
        return sorted(self.df['Name'].tolist())
    
    def validate_stats(self, pokemon_name: str) -> bool:
        """
        Validate that a Pokemon's stats are present and valid.
        
        Args:
            pokemon_name: Name of Pokemon to validate
            
        Returns:
            True if stats are valid, False otherwise
        """
        pokemon = self.get_pokemon_by_name(pokemon_name)
        if pokemon is None:
            return False
        
        # Check all stat columns have numeric values
        for stat_col in self.STAT_COLUMNS:
            val = pokemon.get(stat_col)
            if val is None or not isinstance(val, (int, float)) or val < 0:
                return False
        
        return True
    
    def get_dataset_stats(self) -> dict:
        """Get summary statistics about the dataset."""
        return {
            'total_pokemon': len(self.df),
            'generations': self.df['Generation'].max(),
            'legendary_count': int(self.df['Legendary'].sum()),
            'types': sorted(self.df['Type 1'].unique().tolist()),
            'avg_total_stat': float(self.df['Total'].mean()),
        }
