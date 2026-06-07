"""
Exploratory data analysis for Pokemon dataset.

Creates visualizations to understand patterns and trends in the dataset.
"""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd


def create_stat_distribution_chart(df: pd.DataFrame) -> go.Figure:
    """
    Create a chart showing the distribution of main stats across all Pokemon.
    
    Displays histogram-style distribution for HP, Attack, Defense, and Speed.
    
    Args:
        df: Pokemon dataset DataFrame
        
    Returns:
        Plotly Figure object
    """
    # Prepare data for main stats
    stats_to_plot = ['HP', 'Attack', 'Defense', 'Speed']
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=stats_to_plot,
        specs=[[{"type": "histogram"}, {"type": "histogram"}],
               [{"type": "histogram"}, {"type": "histogram"}]]
    )
    
    positions = [(1, 1), (1, 2), (2, 1), (2, 2)]
    
    for stat, pos in zip(stats_to_plot, positions):
        fig.add_trace(
            go.Histogram(
                x=df[stat],
                name=stat,
                nbinsx=30,
                marker=dict(opacity=0.7),
                showlegend=False
            ),
            row=pos[0], col=pos[1]
        )
    
    # Update layout
    fig.update_xaxes(title_text="Stat Value", row=2, col=1)
    fig.update_xaxes(title_text="Stat Value", row=2, col=2)
    fig.update_yaxes(title_text="Frequency", row=1, col=1)
    fig.update_yaxes(title_text="Frequency", row=2, col=1)
    
    fig.update_layout(
        height=600,
        title_text="Distribution of Main Stats Across All Pokemon",
        showlegend=False
    )
    
    return fig


def create_generation_chart(df: pd.DataFrame) -> go.Figure:
    """
    Create a chart showing the number of Pokemon per generation.
    
    Args:
        df: Pokemon dataset DataFrame
        
    Returns:
        Plotly Figure object
    """
    gen_counts = df.groupby('Generation').size().reset_index(name='Count')
    
    fig = go.Figure(data=[
        go.Bar(
            x=gen_counts['Generation'],
            y=gen_counts['Count'],
            marker=dict(
                color=gen_counts['Count'],
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title="Count")
            ),
            text=gen_counts['Count'],
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title="Number of Pokemon by Generation",
        xaxis_title="Generation",
        yaxis_title="Count",
        height=400,
        showlegend=False
    )
    
    return fig


def create_type_frequency_chart(df: pd.DataFrame) -> go.Figure:
    """
    Create a chart showing the frequency of Pokemon types (Type 1).
    
    Args:
        df: Pokemon dataset DataFrame
        
    Returns:
        Plotly Figure object
    """
    type_counts = df['Type 1'].value_counts().reset_index()
    type_counts.columns = ['Type', 'Count']
    type_counts = type_counts.sort_values('Count', ascending=True)
    
    fig = go.Figure(data=[
        go.Bar(
            x=type_counts['Count'],
            y=type_counts['Type'],
            orientation='h',
            marker=dict(
                color=type_counts['Count'],
                colorscale='Blues',
                showscale=False
            ),
            text=type_counts['Count'],
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title="Pokemon Type Distribution (Primary Type)",
        xaxis_title="Count",
        yaxis_title="Type",
        height=500,
        showlegend=False
    )
    
    return fig


def create_stat_comparison_chart(df: pd.DataFrame, pokemon_name: str = None) -> go.Figure:
    """
    Create a radar chart comparing a Pokemon's stats to dataset averages.
    
    Args:
        df: Pokemon dataset DataFrame
        pokemon_name: Name of Pokemon to compare (optional)
        
    Returns:
        Plotly Figure object
    """
    stats_cols = ['HP', 'Attack', 'Defense', 'Sp. Atk', 'Sp. Def', 'Speed']
    
    # Get average stats
    avg_stats = df[stats_cols].mean()
    
    categories = list(avg_stats.index)
    avg_values = list(avg_stats.values)
    
    fig = go.Figure()
    
    # Add average line
    fig.add_trace(go.Scatterpolar(
        r=avg_values + [avg_values[0]],  # Close the polygon
        theta=categories + [categories[0]],
        fill='toself',
        name='Dataset Average',
        line=dict(color='blue', width=2),
        opacity=0.6
    ))
    
    # Add Pokemon if specified
    if pokemon_name:
        pokemon = df[df['Name'].str.lower() == pokemon_name.lower()]
        if not pokemon.empty:
            pokemon_stats = pokemon[stats_cols].iloc[0].tolist()
            fig.add_trace(go.Scatterpolar(
                r=pokemon_stats + [pokemon_stats[0]],
                theta=categories + [categories[0]],
                fill='toself',
                name=pokemon_name,
                line=dict(color='red', width=2),
                opacity=0.6
            ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 150]
            )
        ),
        title=f"Stat Comparison: {pokemon_name or 'Pokemon'} vs Dataset Average",
        height=500,
        showlegend=True
    )
    
    return fig


def create_legendary_comparison_chart(df: pd.DataFrame) -> go.Figure:
    """
    Create charts comparing legendary vs non-legendary Pokemon stats.
    
    Args:
        df: Pokemon dataset DataFrame
        
    Returns:
        Plotly Figure object
    """
    legendary_stats = df[df['Legendary']]['Total'].describe()
    non_legendary_stats = df[~df['Legendary']]['Total'].describe()
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=("Legendary Pokemon", "Non-Legendary Pokemon"),
        specs=[[{"type": "box"}, {"type": "box"}]]
    )
    
    fig.add_trace(
        go.Box(y=df[df['Legendary']]['Total'], name='Legendary', showlegend=False),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Box(y=df[~df['Legendary']]['Total'], name='Non-Legendary', showlegend=False),
        row=1, col=2
    )
    
    fig.update_yaxes(title_text="Total Stat", row=1, col=1)
    fig.update_yaxes(title_text="Total Stat", row=1, col=2)
    
    fig.update_layout(
        title="Total Stat Distribution: Legendary vs Non-Legendary",
        height=400
    )
    
    return fig
