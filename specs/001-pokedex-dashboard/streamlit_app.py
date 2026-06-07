"""
Streamlit Pokedex Dashboard Application.

Interactive dashboard for exploring Pokemon dataset with individual Pokemon
viewer and exploratory analysis charts.
"""

import streamlit as st
import pandas as pd
from pathlib import Path
import sys

# Add specs directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from data_loader import PokemonDataLoader
from image_utils import ImageResolver
from pokemon_record import PokemonRecord


# Page configuration
st.set_page_config(
    page_title="Pokedex Dashboard",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'loader' not in st.session_state:
    st.session_state.loader = PokemonDataLoader()
    st.session_state.image_resolver = ImageResolver()

loader = st.session_state.loader
image_resolver = st.session_state.image_resolver

# App title
st.title("🎮 Pokedex Dashboard")
st.markdown("Explore individual Pokemon and analyze dataset trends")

# Main layout with tabs
tab1, tab2 = st.tabs(["📊 Pokemon Viewer", "📈 Dataset Explorer"])

# ============================================================================
# TAB 1: POKEMON VIEWER (User Story 1)
# ============================================================================
with tab1:
    st.header("Pokemon Viewer")
    
    # Get all Pokemon names for selector
    pokemon_names = loader.get_pokemon_names()
    
    # Two-column layout: Selector + Display
    col_selector, col_display = st.columns([1, 3])
    
    with col_selector:
        st.subheader("Select Pokemon")
        selected_name = st.selectbox(
            "Choose a Pokemon:",
            options=pokemon_names,
            index=0,
            label_visibility="collapsed"
        )
    
    # Get selected Pokemon data
    pokemon_dict = loader.get_pokemon_by_name(selected_name)
    
    if pokemon_dict:
        pokemon = PokemonRecord.from_dict(pokemon_dict)
        
        with col_display:
            # Create card-like display
            st.subheader(f"#{pokemon.number} {pokemon.name}")
            
            # Display image and main stats in a single row to avoid nested columns
            row = st.columns([1, 0.6, 0.6, 0.6, 0.6, 0.6])

            with row[0]:
                st.markdown("### Image")
                image = image_resolver.load_image(pokemon.name)
                if image:
                    st.image(image, use_column_width=True)
                else:
                    st.info(f"🖼️ No image available for {pokemon.name}")

            # Main Stats placed in the adjacent columns
            stats = pokemon.get_main_stats()
            for idx, (stat_name, value) in enumerate(stats.items()):
                with row[idx + 1]:
                    st.metric(stat_name, value)

            # Types and metadata displayed below the image/stats row
            st.markdown("### Types")
            types_str = " | ".join(pokemon.get_types())
            st.markdown(f"**{types_str}**", unsafe_allow_html=True)

            st.markdown("### Information")
            col_gen, col_leg = st.columns(2)
            with col_gen:
                st.metric("Generation", pokemon.generation)
            with col_leg:
                legendary_status = "✨ Legendary" if pokemon.legendary else "Common"
                st.metric("Status", legendary_status)
            
            # Extended stats
            with st.expander("📋 Extended Stats"):
                all_stats = pokemon.get_all_stats()
                stats_df = pd.DataFrame({
                    'Stat': list(all_stats.keys()),
                    'Value': list(all_stats.values())
                })
                st.dataframe(stats_df, use_container_width=True, hide_index=True)
                
                # Stats comparison to dataset average
                st.markdown("**Stat Comparison to Dataset Average**")
                all_pokemon_stats = loader.df[['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']].mean()
                
                comparison_data = []
                for stat in ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']:
                    pokemon_val = all_stats.get(stat, 0)
                    avg_val = all_pokemon_stats.get(stat, 0)
                    diff = pokemon_val - avg_val
                    comparison_data.append({
                        'Stat': stat,
                        f'{pokemon.name}': pokemon_val,
                        'Dataset Avg': round(avg_val, 1),
                        'Difference': round(diff, 1)
                    })
                
                comparison_df = pd.DataFrame(comparison_data)
                st.dataframe(comparison_df, use_container_width=True, hide_index=True)

# ============================================================================
# TAB 2: DATASET EXPLORER (User Story 2)
# ============================================================================
with tab2:
    st.header("Dataset Explorer")
    st.markdown("Explore trends and patterns in the Pokemon dataset")
    
    # Get dataset info
    dataset_stats = loader.get_dataset_stats()
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Pokemon", dataset_stats['total_pokemon'])
    with col2:
        st.metric("Generations", dataset_stats['generations'])
    with col3:
        st.metric("Legendary", dataset_stats['legendary_count'])
    with col4:
        st.metric("Avg Total Stat", round(dataset_stats['avg_total_stat'], 1))
    
    st.divider()
    
    # Charts section
    st.markdown("### Exploratory Visualizations")
    
    # Import exploration module for charts
    try:
        from exploration import create_stat_distribution_chart, create_generation_chart, create_type_frequency_chart
        
        # Stat distribution
        st.markdown("#### Stat Distribution Across All Pokemon")
        fig_stats = create_stat_distribution_chart(loader.df)
        st.plotly_chart(fig_stats, use_container_width=True)
        
        # Generation coverage
        st.markdown("#### Pokemon by Generation")
        fig_gen = create_generation_chart(loader.df)
        st.plotly_chart(fig_gen, use_container_width=True)
        
        # Type frequency
        st.markdown("#### Type Distribution")
        fig_types = create_type_frequency_chart(loader.df)
        st.plotly_chart(fig_types, use_container_width=True)
        
    except ImportError:
        st.warning("Exploratory charts module not yet available. Charts will be added in Phase 4.")
    
    st.divider()
    
    # Dataset table
    st.markdown("### Full Dataset")
    
    # Add filters
    filter_col1, filter_col2 = st.columns(2)
    
    with filter_col1:
        selected_generation = st.selectbox(
            "Filter by Generation:",
            options=["All"] + sorted(loader.df['Generation'].unique().tolist()),
            index=0
        )
    
    with filter_col2:
        selected_type = st.selectbox(
            "Filter by Type 1:",
            options=["All"] + sorted(loader.df['Type 1'].unique().tolist()),
            index=0
        )
    
    # Apply filters
    filtered_df = loader.df.copy()
    
    if selected_generation != "All":
        filtered_df = filtered_df[filtered_df['Generation'] == int(selected_generation)]
    
    if selected_type != "All":
        filtered_df = filtered_df[filtered_df['Type 1'] == selected_type]
    
    # Display filtered data
    st.dataframe(
        filtered_df[['#', 'Name', 'Type 1', 'Type 2', 'HP', 'Attack', 'Defense', 'Speed', 'Total', 'Generation', 'Legendary']],
        use_container_width=True,
        height=400
    )
    
    st.info(f"Showing {len(filtered_df)} of {len(loader.df)} Pokemon")

# ============================================================================
# SIDEBAR: INFO & HELP
# ============================================================================
with st.sidebar:
    st.markdown("## 📖 About")
    st.markdown("""
    **Pokedex Dashboard** is an interactive explorer for the Pokemon dataset.
    
    - **Tab 1**: View individual Pokemon with stats and images
    - **Tab 2**: Explore dataset trends and patterns
    
    ### Data Sources
    - Pokemon dataset: 800 Pokemon across 7 generations
    - All stats are based on the official dataset
    - Results are fully reproducible
    """)
    
    st.divider()
    
    st.markdown("## 📊 Dataset Statistics")
    st.json(dataset_stats)
    
    st.divider()
    
    st.markdown("## 🛠️ Debug Info")
    if st.checkbox("Show technical details"):
        st.code(f"""
Data Loader: {type(loader).__name__}
Image Resolver: {type(image_resolver).__name__}
Total Pokemon loaded: {len(loader.df)}
Dataset shape: {loader.df.shape}
        """)
