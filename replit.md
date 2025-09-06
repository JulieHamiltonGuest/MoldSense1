# Overview

The Mold Analysis Tool is a Streamlit-based web application designed to help homeowners identify potential mold species through a systematic 4-step analysis process. The application analyzes user-provided descriptions of mold samples and provides preliminary identification, health implications, and actionable recommendations. It emphasizes that professional consultation is required for definitive identification and health assessments.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
The application uses Streamlit as the primary web framework, providing a clean and intuitive user interface. The main entry point is `app.py`, which handles:
- Page configuration and layout management
- Session state management for analysis results
- Sidebar information display with user guidance
- Integration with the core analysis engine

## Core Analysis Engine
The system implements a modular analysis architecture through the `MoldAnalyzer` class:
- **Keyword-based Pattern Matching**: Uses predefined dictionaries to identify mold indicators based on color, texture, smell, growth patterns, and moisture conditions
- **Species-specific Identification**: Maps detected characteristics to known mold species using weighted keyword matching
- **4-Step Analysis Process**: Systematically processes samples through presence detection, species identification, explanation generation, and recommendation formulation

## Data Management
The application uses a structured in-memory database approach via the `MoldDatabase` class:
- **Species Repository**: Comprehensive database of mold species with characteristics, health concerns, and identification markers
- **Hierarchical Data Structure**: Organized by species with nested characteristics including colors, textures, preferred locations, and substrate preferences
- **Static Data Model**: No external database dependencies, using Python dictionaries for fast access

## Report Generation
The system includes a utility module for generating comprehensive text-based reports:
- **Structured Output**: Standardized report format with headers, disclaimers, and analysis sections
- **Timestamped Documentation**: Includes generation timestamps for tracking purposes
- **Multi-step Result Compilation**: Aggregates results from all analysis steps into a cohesive document

## Analysis Workflow
The architecture implements a sequential analysis pipeline:
1. **Presence Detection**: Analyzes input for mold-indicating keywords and patterns
2. **Species Identification**: Matches detected characteristics against known species profiles
3. **Health Assessment**: Evaluates potential health implications based on identified species
4. **Recommendation Engine**: Generates tiered recommendations (immediate, short-term, long-term) based on risk assessment

# External Dependencies

## Primary Framework
- **Streamlit**: Web application framework for creating the user interface and handling user interactions

## Data Processing
- **Pandas**: Data manipulation and analysis library for handling structured data operations
- **DateTime**: Built-in Python module for timestamp generation and date handling

## Utility Libraries
- **IO**: Built-in Python module for handling input/output operations, particularly for report generation
- **Re**: Built-in Python module for regular expression operations (imported but usage not visible in provided code)
- **Typing**: Built-in Python module for type hints and better code documentation

## Note on Architecture
The application is designed as a self-contained system with no external API dependencies, database connections, or third-party service integrations. All mold identification logic and species data are embedded within the application, making it portable and reducing external dependencies.