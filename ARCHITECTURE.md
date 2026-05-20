# AstroLife System Architecture

## Complete System Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                          USER INTERFACE                              │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │              📱 Mobile App (React Native/Expo)                │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌──────────────────────┐  │  │
│  │  │   Input     │  │   Chart     │  │   AI Analysis        │  │  │
│  │  │   Screen    │  │   Screen    │  │   Screen             │  │  │
│  │  │             │  │             │  │                      │  │  │
│  │  │ • Date      │  │ • 16 Planets│  │ • Complete Reading   │  │  │
│  │  │ • Time      │  │ • Houses    │  │ • Planet Analysis    │  │  │
│  │  │ • Location  │  │ • Lagna     │  │ • House Analysis     │  │  │
│  │  │             │  │ • Colors    │  │ • Domain Focus       │  │  │
│  │  └─────────────┘  └─────────────┘  └──────────────────────┘  │  │
│  └───────────────────────────────────────────────────────────────┘  │
└──────────────────────────┬──────────────────────────────────────────┘
                           │ HTTP REST API
                           ↓
┌─────────────────────────────────────────────────────────────────────┐
│                      BACKEND SERVICES                                │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │              🐍 FastAPI Backend (Python)                      │  │
│  │  ┌────────────────────┐  ┌─────────────────────────────────┐ │  │
│  │  │   REST API         │  │   Chart Calculator Engine       │ │  │
│  │  │   Endpoints        │  │                                 │ │  │
│  │  │                    │  │   ┌─────────────────────────┐   │ │  │
│  │  │ • /calculate-chart │◄─┤   │ Swiss Ephemeris         │   │ │  │
│  │  │ • /analyze         │  │   │ • Sun                   │   │ │  │
│  │  │ • /analyze/planet  │  │   │ • Moon                  │   │ │  │
│  │  │ • /analyze/house   │  │   │ • Mars, Mercury, etc.   │   │ │  │
│  │  │ • /analysis-types  │  │   │ • Rahu, Ketu            │   │ │  │
│  │  │                    │  │   │ • Uranus, Neptune, Pluto│   │ │  │
│  │  └────────────────────┘  │   │ • Planet X, Y, Z        │   │ │  │
│  │                           │   │ • Chiron                │   │ │  │
│  │                           │   └─────────────────────────┘   │ │  │
│  │                           │                                 │ │  │
│  │                           │   ┌─────────────────────────┐   │ │  │
│  │                           │   │ Calculations            │   │ │  │
│  │                           │   │ • Lagna                 │   │ │  │
│  │                           │   │ • Houses (Placidus)     │   │ │  │
│  │                           │   │ • Nakshatras            │   │ │  │
│  │                           │   │ • Retrograde            │   │ │  │
│  │                           │   │ • Exaltation/Debil      │   │ │  │
│  │                           │   │ • Color Coding          │   │ │  │
│  │                           │   └─────────────────────────┘   │ │  │
│  │                           └─────────────────────────────────┘ │  │
│  └───────────────────────────────────────────────────────────────┘  │
└──────────────────────────┬──────────────────────────────────────────┘
                           │ MCP Protocol (stdio)
                           ↓
┌─────────────────────────────────────────────────────────────────────┐
│                      AI ANALYSIS LAYER                               │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │           🤖 MCP Server (Node.js/TypeScript)                  │  │
│  │  ┌─────────────────────────────────────────────────────────┐  │  │
│  │  │                    7 MCP Tools                          │  │  │
│  │  │                                                         │  │  │
│  │  │  1. analyze_complete_chart    - Full overview          │  │  │
│  │  │  2. analyze_planet            - Planet deep dive       │  │  │
│  │  │  3. analyze_house             - House interpretation   │  │  │
│  │  │  4. analyze_life_domain       - Career, love, etc.     │  │  │
│  │  │  5. analyze_dasha_period      - Timing analysis        │  │  │
│  │  │  6. identify_yogas            - Combinations           │  │  │
│  │  │  7. compatibility_analysis    - Relationship match     │  │  │
│  │  │                                                         │  │  │
│  │  └─────────────────────────────────────────────────────────┘  │  │
│  │                              ↓                                 │  │
│  │  ┌─────────────────────────────────────────────────────────┐  │  │
│  │  │              Skillset Loader System                     │  │  │
│  │  │  Loads .md templates from /skillsets directory         │  │  │
│  │  └─────────────────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────────────────┘  │
└──────────────────────────┬──────────────────────────────────────────┘
                           │ Anthropic API
                           ↓
┌─────────────────────────────────────────────────────────────────────┐
│                      KNOWLEDGE BASE                                  │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │              📚 Claude AI Skillsets (Markdown)                │  │
│  │                                                               │  │
│  │  ┌─────────────────────────────────────────────────────────┐ │  │
│  │  │  Core Skillsets                                         │ │  │
│  │  │  • chart_overview.md      - Master framework (4000w)    │ │  │
│  │  │  • lagna_analysis.md      - Ascendant deep dive         │ │  │
│  │  │  • planetary_strength.md  - Strength assessment          │ │  │
│  │  │  • dasha_interpretation.md- Time period analysis         │ │  │
│  │  └─────────────────────────────────────────────────────────┘ │  │
│  │                                                               │  │
│  │  ┌─────────────────────────────────────────────────────────┐ │  │
│  │  │  16 Planetary Skillsets                                 │ │  │
│  │  │  • planet_sun.md          - Ego, father, authority      │ │  │
│  │  │  • planet_moon.md         - Mind, emotions, mother      │ │  │
│  │  │  • planet_mars.md         - Energy, action, courage     │ │  │
│  │  │  • planet_uranus.md       - Revolution, change (2500w)  │ │  │
│  │  │  • planet_neptune.md      - Spirituality, illusion      │ │  │
│  │  │  • planet_pluto.md        - Transformation, power       │ │  │
│  │  │  • planet_x.md            - Collective consciousness    │ │  │
│  │  │  • planet_y.md            - Spiritual evolution         │ │  │
│  │  │  • planet_z.md            - Universal awareness         │ │  │
│  │  │  • planet_chiron.md       - Wounded healer              │ │  │
│  │  │  ... + 6 more traditional planets                       │ │  │
│  │  └─────────────────────────────────────────────────────────┘ │  │
│  │                                                               │  │
│  │  ┌─────────────────────────────────────────────────────────┐ │  │
│  │  │  12 House Skillsets                                     │ │  │
│  │  │  • house_01_self.md       - Identity, body, life path   │ │  │
│  │  │  • house_02_wealth.md     - Money, family, values       │ │  │
│  │  │  • house_07_partnership.md- Marriage, business          │ │  │
│  │  │  • house_10_career.md     - Status, reputation          │ │  │
│  │  │  ... + 8 more houses                                    │ │  │
│  │  └─────────────────────────────────────────────────────────┘ │  │
│  │                                                               │  │
│  │  ┌─────────────────────────────────────────────────────────┐ │  │
│  │  │  Life Domain Skillsets                                  │ │  │
│  │  │  • career_profession.md   - 10th house, Saturn, Jupiter │ │  │
│  │  │  • relationships_marriage.md- 7th house, Venus, Rahu    │ │  │
│  │  │  • wealth_finances.md     - 2nd, 11th houses            │ │  │
│  │  │  • health_vitality.md     - 1st, 6th houses             │ │  │
│  │  │  • spirituality_growth.md - 12th, 9th houses            │ │  │
│  │  │  ... + more domains                                     │ │  │
│  │  └─────────────────────────────────────────────────────────┘ │  │
│  │                                                               │  │
│  │  ┌─────────────────────────────────────────────────────────┐ │  │
│  │  │  Yoga Skillsets                                         │ │  │
│  │  │  • raja_yogas.md          - Success combinations        │ │  │
│  │  │  • dhana_yogas.md         - Wealth combinations         │ │  │
│  │  │  • relationship_yogas.md  - Marriage combinations       │ │  │
│  │  │  • spiritual_yogas.md     - Moksha combinations         │ │  │
│  │  │  • outer_planet_yogas.md  - Modern combinations         │ │  │
│  │  └─────────────────────────────────────────────────────────┘ │  │
│  └───────────────────────────────────────────────────────────────┘  │
└──────────────────────────┬──────────────────────────────────────────┘
                           │
                           ↓
┌─────────────────────────────────────────────────────────────────────┐
│                       CLAUDE AI ENGINE                               │
│  ┌───────────────────────────────────────────────────────────────┐  │
│  │              🧠 Claude Sonnet 4 (Anthropic)                   │  │
│  │                                                               │  │
│  │  • Receives: Chart data + Skillset context + User query      │  │
│  │  • Processes: 16-planet analysis with framework               │  │
│  │  • Returns: Detailed, insightful interpretation              │  │
│  │                                                               │  │
│  │  Following Greenstone Lobo Principles:                        │  │
│  │  ✅ Scientific & psychological approach                       │  │
│  │  ✅ Self-awareness focused                                    │  │
│  │  ✅ Practical, actionable guidance                           │  │
│  │  ❌ No superstition or blind faith                           │  │
│  │  ❌ No gemstone prescriptions                                │  │
│  │  ❌ No ritual remedies                                       │  │
│  └───────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
```

## Data Flow

### 1. Chart Calculation Flow
```
User Input (Date/Time/Location)
    ↓
Geographic Conversion (Geopy)
    ↓
Julian Day Calculation
    ↓
Swiss Ephemeris Query
    ↓
16 Planetary Positions Calculated
    ↓
Lagna & Houses Determined
    ↓
Dignity/Strength Assessment
    ↓
Color Coding Applied
    ↓
Chart Data JSON
    ↓
Return to Mobile App
```

### 2. AI Analysis Flow
```
Chart Data + User Query
    ↓
API POST to /api/analyze
    ↓
Backend formats chart context
    ↓
MCP Server receives request
    ↓
Loads relevant skillset(s) from .md files
    ↓
Constructs prompt with:
  • Skillset framework
  • Chart data
  • User query
    ↓
Sends to Claude API
    ↓
Claude analyzes using:
  • 16-planet positions
  • Exaltation/debilitation
  • House placements
  • Aspects
  • Yogas
  • Framework guidelines
    ↓
Returns detailed interpretation
    ↓
MCP Server formats response
    ↓
Backend returns to mobile app
    ↓
User sees analysis
```

## Component Interactions

```
┌──────────────┐         ┌──────────────┐         ┌──────────────┐
│              │  HTTP   │              │  stdio  │              │
│  Mobile App  │◄───────►│   Backend    │◄───────►│ MCP Server   │
│              │ REST    │   (FastAPI)  │  MCP    │              │
└──────────────┘         └──────────────┘         └──────┬───────┘
                                                          │
                                                          │ HTTPS
                                                          │
                                                    ┌─────▼─────┐
                                                    │           │
                                                    │  Claude   │
                                                    │    AI     │
                                                    │           │
                                                    └───────────┘
```

## Technology Stack Layers

```
┌─────────────────────────────────────────────────────────────┐
│                      Presentation Layer                      │
│  React Native • TypeScript • Expo • AsyncStorage            │
└─────────────────────────────────────────────────────────────┘
                             ↕
┌─────────────────────────────────────────────────────────────┐
│                      API/Business Layer                      │
│  FastAPI • Pydantic • Python 3.11+ • Uvicorn                │
└─────────────────────────────────────────────────────────────┘
                             ↕
┌─────────────────────────────────────────────────────────────┐
│                      Calculation Layer                       │
│  Swiss Ephemeris • PyTZ • Geopy • NumPy                     │
└─────────────────────────────────────────────────────────────┘
                             ↕
┌─────────────────────────────────────────────────────────────┐
│                      Integration Layer                       │
│  MCP Server • Node.js • TypeScript • MCP SDK                │
└─────────────────────────────────────────────────────────────┘
                             ↕
┌─────────────────────────────────────────────────────────────┐
│                      AI Analysis Layer                       │
│  Claude Sonnet 4 • Anthropic API • Markdown Skillsets       │
└─────────────────────────────────────────────────────────────┘
```

## File System Organization

```
astrolife/
│
├── 📱 Mobile Layer
│   └── mobile/
│       ├── App.tsx              (500 lines)
│       └── package.json
│
├── 🐍 Backend Layer
│   └── backend/
│       ├── main.py              (400 lines)
│       ├── core/
│       │   └── chart_calculator.py  (600 lines)
│       └── requirements.txt
│
├── 🤖 MCP Integration Layer
│   └── mcp-server/
│       ├── src/
│       │   └── index.ts         (500 lines)
│       ├── package.json
│       └── tsconfig.json
│
├── 📚 Knowledge Base Layer
│   └── skillsets/
│       ├── README.md
│       ├── chart_overview.md    (4000 words)
│       ├── planet_uranus.md     (2500 words)
│       └── [40+ more skillsets to be added]
│
└── 📖 Documentation Layer
    ├── README.md
    ├── SETUP.md                 (4000 words)
    ├── QUICKSTART.md            (2000 words)
    ├── PROJECT_SUMMARY.md       (4000 words)
    ├── ARCHITECTURE.md          (this file)
    └── docs/
        └── greenstone-lobo-framework.md  (5000 words)
```

## Key Algorithms

### Planetary Position Calculation
1. Input: Birth date/time/location
2. Convert to Julian Day (UTC)
3. Query Swiss Ephemeris for planet longitude
4. Apply Lahiri ayanamsa (sidereal correction)
5. Determine sign (longitude / 30)
6. Calculate degree within sign (longitude % 30)
7. Determine nakshatra ((longitude / 13.333) % 27)
8. Check retrograde (negative daily motion)
9. Assess dignity (exaltation/debilitation/own sign)
10. Apply color coding

### Lagna Calculation
1. Input: Julian Day + latitude/longitude
2. Calculate house cusps (Placidus system)
3. Extract Ascendant from ascmc array
4. Apply sidereal correction (ayanamsa)
5. Determine sign and degree
6. Return Lagna position

### Dignity Assessment
1. Check exaltation (planet in exalted sign ± 5°)
2. Check debilitation (planet in debilitated sign ± 5°)
3. Check own sign (planet in ruled sign)
4. Check friendly/enemy signs
5. Assess house position (kendra/trikona/dusthana)
6. Consider combustion (near Sun)
7. Return dignity status + color code

## Security & Privacy

```
┌─────────────────────────────────────────────────────────────┐
│                      Security Layers                         │
│                                                              │
│  🔒 API Layer                                                │
│     • CORS configuration                                     │
│     • Input validation (Pydantic)                            │
│     • Rate limiting (optional)                               │
│                                                              │
│  🔐 MCP Layer                                                │
│     • API key authentication                                 │
│     • Stdio isolation                                        │
│     • Environment variables                                  │
│                                                              │
│  🛡️ Data Layer                                               │
│     • Local storage only (AsyncStorage)                      │
│     • No cloud persistence by default                        │
│     • Optional PostgreSQL for user choice                    │
│                                                              │
│  🔑 Privacy                                                  │
│     • Birth data processed, not stored                       │
│     • Analysis ephemeral                                     │
│     • No tracking or analytics                               │
└─────────────────────────────────────────────────────────────┘
```

## Scalability

### Current Capacity
- **Calculations:** Instant (Swiss Ephemeris is fast)
- **AI Analysis:** ~5-10 seconds per query (Claude API)
- **Concurrent Users:** Limited by backend server
- **Storage:** Minimal (calculations are stateless)

### Scaling Options
1. **Horizontal Scaling:** Deploy multiple backend instances
2. **Caching:** Redis for chart data
3. **Queue:** Celery/RQ for async analysis
4. **CDN:** Serve static skillsets
5. **Database:** PostgreSQL with connection pooling
6. **Load Balancer:** Nginx/HAProxy

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Production Setup                        │
│                                                              │
│  ┌────────────┐      ┌────────────┐      ┌────────────┐    │
│  │  App Store │      │Google Play │      │    Web     │    │
│  │   (iOS)    │      │  (Android) │      │  (Expo)    │    │
│  └──────┬─────┘      └──────┬─────┘      └──────┬─────┘    │
│         │                   │                   │           │
│         └───────────────────┴───────────────────┘           │
│                             │                               │
│                    ┌────────▼────────┐                      │
│                    │   Mobile Apps   │                      │
│                    └────────┬────────┘                      │
│                             │                               │
│                    ┌────────▼────────┐                      │
│                    │  Load Balancer  │                      │
│                    │     (Nginx)     │                      │
│                    └────────┬────────┘                      │
│                             │                               │
│         ┌───────────────────┼───────────────────┐           │
│         │                   │                   │           │
│   ┌─────▼─────┐      ┌─────▼─────┐      ┌─────▼─────┐     │
│   │ Backend 1 │      │ Backend 2 │      │ Backend N │     │
│   │ (FastAPI) │      │ (FastAPI) │      │ (FastAPI) │     │
│   └─────┬─────┘      └─────┬─────┘      └─────┬─────┘     │
│         │                   │                   │           │
│         └───────────────────┴───────────────────┘           │
│                             │                               │
│                    ┌────────▼────────┐                      │
│                    │   PostgreSQL    │                      │
│                    │   (optional)    │                      │
│                    └─────────────────┘                      │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              MCP Server (Local/Secure)                │  │
│  │  Runs in trusted environment, connects to Claude API  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

**This architecture enables:**
- ⚡ Fast chart calculations
- 🧠 Intelligent AI analysis
- 📱 Beautiful user experience
- 🔧 Easy extensibility
- 🌍 Global scalability
