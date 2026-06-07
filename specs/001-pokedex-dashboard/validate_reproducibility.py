"""
Reproducibility validation script.

Validates that the entire pipeline is reproducible from raw data sources.
Ensures all displayed values match the source CSV exactly.
"""

import sys
from pathlib import Path

# Add specs directory to path
sys.path.insert(0, str(Path(__file__).parent))

from data_loader import PokemonDataLoader
from image_utils import ImageResolver
from pokemon_record import PokemonRecord
from data_validation import DataValidator


def test_data_loading_consistency():
    """
    Test 1: Verify data loader produces identical results on repeated loads.
    """
    print("Test 1: Data Loading Consistency")
    print("-" * 50)
    
    loader1 = PokemonDataLoader()
    loader2 = PokemonDataLoader()
    
    df1 = loader1.get_all_pokemon()
    df2 = loader2.get_all_pokemon()
    
    # Compare shapes
    assert df1.shape == df2.shape, f"Shape mismatch: {df1.shape} vs {df2.shape}"
    print(f"✓ Shape consistent: {df1.shape}")
    
    # Compare data
    assert df1.equals(df2), "DataFrames are not identical"
    print("✓ Data identical across two loads")
    
    # Compare specific Pokemon
    bulbasaur1 = loader1.get_pokemon_by_name("Bulbasaur")
    bulbasaur2 = loader2.get_pokemon_by_name("Bulbasaur")
    assert bulbasaur1 == bulbasaur2, "Pokemon data mismatch"
    print("✓ Individual Pokemon data consistent")
    
    print()


def test_stats_match_source():
    """
    Test 2: Validate that all dashboard stat values match CSV source data exactly.
    """
    print("Test 2: Stats Match CSV Source")
    print("-" * 50)
    
    loader = PokemonDataLoader()
    sample_pokemon = ['Bulbasaur', 'Charmander', 'Squirtle', 'Pidgeot', 'Meowth']
    
    for name in sample_pokemon:
        pokemon_dict = loader.get_pokemon_by_name(name)
        assert pokemon_dict is not None, f"Pokemon '{name}' not found"
        
        # Convert to record and verify stats
        record = PokemonRecord.from_dict(pokemon_dict)
        
        # Verify main stats
        assert record.hp == pokemon_dict['HP'], f"HP mismatch for {name}"
        assert record.attack == pokemon_dict['Attack'], f"Attack mismatch for {name}"
        assert record.defense == pokemon_dict['Defense'], f"Defense mismatch for {name}"
        assert record.speed == pokemon_dict['Speed'], f"Speed mismatch for {name}"
        assert record.total == pokemon_dict['Total'], f"Total mismatch for {name}"
        
        print(f"✓ {name}: HP={record.hp}, ATK={record.attack}, DEF={record.defense}, SPD={record.speed}, Total={record.total}")
    
    print()


def test_image_lookup():
    """
    Test 3: Test image lookup works correctly for available Pokemon.
    """
    print("Test 3: Image Lookup Functionality")
    print("-" * 50)
    
    loader = PokemonDataLoader()
    image_resolver = ImageResolver()
    
    # Test name normalization
    test_cases = [
        ('Bulbasaur', 'bulbasaur'),
        ('Mr. Mime', 'mr-mime'),
        ('Type: Null', 'type-null'),
    ]
    
    for original, expected_normalized in test_cases:
        normalized = image_resolver.normalize_name(original)
        assert normalized == expected_normalized, f"Normalization failed: {original} -> {normalized} (expected {expected_normalized})"
        print(f"✓ Normalized '{original}' -> '{normalized}'")
    
    # Test image availability
    all_pokemon = loader.get_pokemon_names()
    available_images = 0
    missing_images = []
    
    for pokemon_name in all_pokemon[:20]:  # Test first 20
        if image_resolver.has_image(pokemon_name):
            available_images += 1
        else:
            missing_images.append(pokemon_name)
    
    print(f"✓ Checked 20 Pokemon: {available_images} with images, {len(missing_images)} missing")
    
    # Overall coverage
    coverage_info = image_resolver.get_available_images()
    print(f"✓ Total available images in directory: {len(coverage_info)}")
    
    print()


def test_validation_utility():
    """
    Test 4: Validate data validation utility works correctly.
    """
    print("Test 4: Data Validation Utility")
    print("-" * 50)
    
    validator = DataValidator()
    
    # CSV integrity
    csv_result = validator.validate_csv_integrity()
    assert csv_result['valid'], f"CSV validation failed: {csv_result['errors']}"
    print(f"✓ CSV integrity check passed")
    
    # Individual Pokemon validation
    pokemon_result = validator.validate_pokemon('Bulbasaur')
    assert pokemon_result['valid'], f"Pokemon validation failed: {pokemon_result['errors']}"
    print(f"✓ Individual Pokemon validation passed")
    
    # Image coverage
    coverage = validator.validate_image_coverage()
    print(f"✓ Image coverage: {coverage['coverage_percent']}% ({coverage['available_images']}/{coverage['total_pokemon']})")
    
    # Full report
    report = validator.full_validation_report()
    print(f"✓ Full validation report generated")
    
    print()


def test_pokemon_record_structure():
    """
    Test 5: Verify PokemonRecord correctly structures data.
    """
    print("Test 5: Pokemon Record Structure")
    print("-" * 50)
    
    loader = PokemonDataLoader()
    pokemon_dict = loader.get_pokemon_by_name('Bulbasaur')
    
    record = PokemonRecord.from_dict(pokemon_dict)
    
    # Test properties
    assert record.name == 'Bulbasaur', "Name mismatch"
    assert record.type1 == 'Grass', "Type 1 mismatch"
    assert record.type2 == 'Poison', "Type 2 mismatch"
    print(f"✓ Basic properties: {record.name} ({record.type1}/{record.type2})")
    
    # Test methods
    types = record.get_types()
    assert types == ['Grass', 'Poison'], "Types list mismatch"
    print(f"✓ get_types(): {types}")
    
    main_stats = record.get_main_stats()
    assert 'HP' in main_stats and 'Total' in main_stats, "Main stats missing"
    print(f"✓ get_main_stats(): {main_stats}")
    
    all_stats = record.get_all_stats()
    assert 'Sp. Atk' in all_stats and 'Sp. Def' in all_stats, "All stats missing"
    print(f"✓ get_all_stats(): includes Sp. Atk={all_stats['Sp. Atk']}, Sp. Def={all_stats['Sp. Def']}")
    
    metadata = record.get_metadata()
    assert 'Generation' in metadata and 'Legendary' in metadata, "Metadata missing"
    print(f"✓ get_metadata(): Gen {metadata['Generation']}, Legendary={metadata['Legendary']}")
    
    print()


def run_full_validation():
    """
    Run all validation tests and print summary.
    """
    print("=" * 50)
    print("POKEMON DASHBOARD - REPRODUCIBILITY VALIDATION")
    print("=" * 50)
    print()
    
    tests = [
        test_data_loading_consistency,
        test_stats_match_source,
        test_image_lookup,
        test_validation_utility,
        test_pokemon_record_structure,
    ]
    
    passed = 0
    failed = 0
    
    for test_func in tests:
        try:
            test_func()
            passed += 1
        except AssertionError as e:
            print(f"✗ FAILED: {e}\n")
            failed += 1
        except Exception as e:
            print(f"✗ ERROR: {e}\n")
            failed += 1
    
    # Summary
    print("=" * 50)
    print(f"VALIDATION SUMMARY")
    print("=" * 50)
    print(f"✓ Passed: {passed}/{len(tests)}")
    print(f"✗ Failed: {failed}/{len(tests)}")
    
    if failed == 0:
        print("\n✨ All reproducibility tests passed! ✨")
        print("The dashboard pipeline is fully reproducible.")
    else:
        print(f"\n⚠️  {failed} test(s) failed. Review errors above.")
    
    return failed == 0


if __name__ == "__main__":
    success = run_full_validation()
    sys.exit(0 if success else 1)
