# AstroLife - Modern Vedic Astrology App

A comprehensive mobile application for Vedic astrology analysis based on modern scientific principles inspired by Greenstone Lobo's methodology.

## Architecture

### Components

1. **Mobile App (React Native/Expo)**
   - Cross-platform iOS/Android app
   - User interface for birth chart input
   - Interactive chart visualization
   - Chat interface for AI-powered insights

2. **Backend Engine (Python/FastAPI)**
   - Astronomical calculations (Swiss Ephemeris)
   - Lagna chart generation
   - Dasha calculations
   - Planetary positions and aspects
   - Yoga detection

3. **MCP Server (Node.js)**
   - Model Context Protocol server
   - Interfaces with Claude API
   - Astrology domain skillsets
   - Context-aware insights generation

4. **Claude Skillsets**
   - Modular prompt templates for each astrology domain
   - Reusable analysis frameworks
   - Life theme interpretations

## Features

### Chart Analysis
- Lagna (Ascendant) chart calculation
- Planetary positions with exaltation/debilitation status
- House analysis (12 houses)
- Dasha systems (Vimshottari, Yogini, etc.)
- Yoga detection and analysis

### Life Domains
- **Self & Identity** (1st house, Lagna)
- **Wealth & Family** (2nd house)
- **Siblings & Communication** (3rd house)
- **Mother & Home** (4th house)
- **Children & Creativity** (5th house)
- **Health & Enemies** (6th house)
- **Partnership & Marriage** (7th house)
- **Transformation & Crisis** (8th house)
- **Father & Luck** (9th house)
- **Career & Status** (10th house)
- **Gains & Network** (11th house)
- **Subconscious & Liberation** (12th house)

### Planetary Analysis
- Sun (Ego, Father, Authority)
- Moon (Mind, Mother, Emotions)
- Mars (Energy, Siblings, Courage)
- Mercury (Communication, Intelligence)
- Jupiter (Wisdom, Expansion, Luck)
- Venus (Love, Beauty, Relationships)
- Saturn (Discipline, Karma, Challenges)
- Rahu (Obsession, Innovation, Foreign)
- Ketu (Detachment, Spirituality, Past)

### Visual Coding System
- **Colors**: Green (benefic), Red (malefic), Black (neutral)
- **Symbols**: Circles (planets), Squares (houses)
- **Strength Indicators**: Gold (exalted), Cyan (own sign), Gray (debilitated)

## Tech Stack

- **Mobile**: React Native with Expo
- **Backend**: Python 3.11+ with FastAPI
- **MCP Server**: Node.js with TypeScript
- **Database**: PostgreSQL for user data
- **AI**: Claude API via MCP
- **Calculations**: Swiss Ephemeris (pyswisseph)

## Getting Started

See individual component READMEs:
- `/mobile` - Mobile app setup
- `/backend` - Backend API setup
- `/mcp-server` - MCP server setup
- `/skillsets` - Claude skillset documentation
