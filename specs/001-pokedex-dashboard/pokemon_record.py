"""
Pokemon record data structure.

Represents a single Pokemon with all its attributes and provides
utility methods for display and analysis.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class PokemonRecord:
    """Data container for a single Pokemon record."""
    
    number: int
    name: str
    type1: str
    type2: Optional[str]
    hp: int
    attack: int
    defense: int
    sp_atk: int
    sp_def: int
    speed: int
    total: int
    generation: int
    legendary: bool
    
    @classmethod
    def from_dict(cls, data: dict) -> 'PokemonRecord':
        """
        Create a PokemonRecord from a dictionary (e.g., from pandas DataFrame row).
        
        Args:
            data: Dictionary with Pokemon data
            
        Returns:
            PokemonRecord instance
        """
        return cls(
            number=int(data['#']),
            name=str(data['Name']),
            type1=str(data['Type 1']),
            type2=str(data['Type 2']) if data['Type 2'] and str(data['Type 2']).lower() != 'nan' else None,
            hp=int(data['HP']),
            attack=int(data['Attack']),
            defense=int(data['Defense']),
            sp_atk=int(data['Sp. Atk']),
            sp_def=int(data['Sp. Def']),
            speed=int(data['Speed']),
            total=int(data['Total']),
            generation=int(data['Generation']),
            legendary=bool(data['Legendary'])
        )
    
    def get_types(self) -> list:
        """
        Get list of types for this Pokemon.
        
        Returns:
            List with one or two type strings
        """
        types = [self.type1]
        if self.type2:
            types.append(self.type2)
        return types
    
    def get_main_stats(self) -> dict:
        """
        Get the main stats displayed in the dashboard.
        
        Returns:
            Dictionary with primary stats
        """
        return {
            'HP': self.hp,
            'Attack': self.attack,
            'Defense': self.defense,
            'Speed': self.speed,
            'Total': self.total,
        }
    
    def get_all_stats(self) -> dict:
        """
        Get all stats including special attack and defense.
        
        Returns:
            Dictionary with all stats
        """
        return {
            'HP': self.hp,
            'Attack': self.attack,
            'Defense': self.defense,
            'Sp. Atk': self.sp_atk,
            'Sp. Def': self.sp_def,
            'Speed': self.speed,
            'Total': self.total,
        }
    
    def get_metadata(self) -> dict:
        """
        Get metadata (generation, legendary status).
        
        Returns:
            Dictionary with metadata
        """
        return {
            'Generation': self.generation,
            'Legendary': self.legendary,
        }
    
    def __str__(self) -> str:
        """String representation."""
        types_str = f"{self.type1}/{self.type2}" if self.type2 else self.type1
        return f"#{self.number} {self.name} ({types_str}) Total: {self.total}"
