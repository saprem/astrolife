# AstroLife Claude Skillsets - Greenstone Lobo's 16-Planetary System

Modern Vedic astrology analysis incorporating traditional planets + outer planets + trans-Neptunian objects.

## 16 Planetary Bodies

**Traditional**: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu
**Outer Planets**: Uranus, Neptune, Pluto
**Trans-Neptunian**: Planet X (2007 RH283), Planet Y (1999 JV127), Planet Z (2008 FC76)
**Asteroid**: Chiron

## Skillset Categories

### Core Analysis (Master Skillsets)
- `chart_overview.md` - Complete 16-planet chart analysis
- `lagna_analysis.md` - Ascendant and identity with all planetary influences
- `planetary_strength.md` - Strength assessment for all 16 bodies
- `dasha_interpretation.md` - Time period analysis with outer planet transits

### House Analysis (12 Skillsets)
Each analyzes the house with all 16 planetary influences:
- `house_01_self_identity.md` - 1st house, Lagna, physical body
- `house_02_wealth_family.md` - 2nd house, finances, speech
- `house_03_communication.md` - 3rd house, siblings, courage
- `house_04_home_mother.md` - 4th house, emotions, property
- `house_05_children_creativity.md` - 5th house, romance, intelligence
- `house_06_health_service.md` - 6th house, enemies, daily work
- `house_07_partnership.md` - 7th house, marriage, business
- `house_08_transformation.md` - 8th house, crisis, occult
- `house_09_dharma_luck.md` - 9th house, father, higher wisdom
- `house_10_career_status.md` - 10th house, reputation, authority
- `house_11_gains_network.md` - 11th house, income, friends
- `house_12_liberation.md` - 12th house, moksha, foreign lands

### Individual Planetary Skillsets (16 Skillsets)
- `planet_sun.md` - Ego, father, soul purpose
- `planet_moon.md` - Mind, emotions, mother
- `planet_mars.md` - Energy, action, courage
- `planet_mercury.md` - Intelligence, communication
- `planet_jupiter.md` - Wisdom, expansion, luck
- `planet_venus.md` - Love, beauty, relationships
- `planet_saturn.md` - Karma, discipline, structure
- `planet_rahu.md` - Obsession, innovation, future
- `planet_ketu.md` - Detachment, spirituality, past
- `planet_uranus.md` - Revolution, sudden change, technology
- `planet_neptune.md` - Spirituality, illusion, transcendence
- `planet_pluto.md` - Transformation, power, rebirth
- `planet_x.md` - Collective consciousness, generational
- `planet_y.md` - Spiritual evolution, karmic resolution
- `planet_z.md` - Universal awareness, cosmic wisdom
- `planet_chiron.md` - Wounded healer, teaching through pain

### Yoga Skillsets (Modern Combinations)
- `raja_yogas.md` - Success and power combinations
- `dhana_yogas.md` - Wealth combinations
- `relationship_yogas.md` - Marriage and partnership
- `spiritual_yogas.md` - Moksha and enlightenment
- `outer_planet_yogas.md` - Modern combinations with Uranus/Neptune/Pluto
- `generational_patterns.md` - TNO influences on life purpose

### Life Domain Skillsets
- `career_profession.md` - 10th house, Saturn, Jupiter analysis
- `relationships_marriage.md` - 7th house, Venus, Rahu/Ketu axis
- `wealth_finances.md` - 2nd, 11th houses, Jupiter, Venus
- `health_vitality.md` - 1st, 6th houses, Sun, Mars
- `spirituality_growth.md` - 12th, 9th houses, Ketu, Neptune
- `family_heritage.md` - 4th house, Moon, IC analysis
- `creativity_children.md` - 5th house, Venus, Jupiter
- `communication_learning.md` - 3rd house, Mercury
- `transformation_crisis.md` - 8th house, Pluto, Saturn
- `network_community.md` - 11th house, Uranus, Rahu

## Skillset Structure

Each skillset file contains:

```markdown
# [Skillset Name]

## Context Required
- Birth chart data with all 16 planetary positions
- House cusps and Lagna
- Current dasha periods
- Relevant transits

## Analysis Framework
[Step-by-step analysis process]

## Interpretation Guidelines
[How to read combinations]

## Color Coding
- Gold: Exalted, powerful
- Green: Beneficial, well-placed
- Cyan: Own sign, friendly
- Black: Neutral
- Red: Malefic, afflicted
- Gray: Weak, combust

## Output Format
[Structured response template]

## Example Queries
[Sample questions this skillset answers]
```

## Usage by MCP Server

The MCP server loads these skillsets and:
1. Receives user query + birth chart data
2. Selects relevant skillset(s)
3. Injects chart data into skillset context
4. Sends to Claude API
5. Returns formatted insights

## Modern Scientific Approach

Following Greenstone Lobo's principles:
- ✅ Astronomical accuracy (Swiss Ephemeris)
- ✅ Psychological insights
- ✅ No superstition or blind faith
- ✅ No gemstone prescriptions
- ✅ No ritual remedies
- ✅ Focus on self-awareness and growth
- ✅ Practical, actionable guidance
