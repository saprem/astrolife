# AstroLife - Quick Start Guide

Get up and running with the 16-planetary astrology app in 15 minutes.

## What You're Building

A complete astrology application featuring:
- ✨ **16-Planet Chart Calculation** (Traditional + Outer Planets + TNOs + Chiron)
- 🤖 **AI-Powered Analysis** via Claude & MCP
- 📱 **Mobile App** (iOS/Android via React Native)
- 🔮 **Greenstone Lobo Method** (Modern, scientific, no superstition)

## Quick Setup (3 Steps)

### Step 1: Backend (5 minutes)

```bash
cd backend

# Setup Python environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start server
python main.py
```

**✅ Test:** Visit http://localhost:8000/api/test-chart

### Step 2: MCP Server (3 minutes)

```bash
cd mcp-server

# Install Node dependencies
npm install

# Add your API key
echo 'ANTHROPIC_API_KEY=your_key_here' > .env

# Build and run
npm run build
npm run dev
```

**✅ Test:** MCP server will show "AstroLife MCP Server running on stdio"

### Step 3: Mobile App (2 minutes)

```bash
cd mobile

# Install dependencies
npm install

# Start Expo
npm start
```

**✅ Test:** Scan QR code with Expo Go app or press 'i' for iOS simulator

## First Chart Calculation

### Via API (cURL)

```bash
curl -X POST http://localhost:8000/api/calculate-chart \
  -H "Content-Type: application/json" \
  -d '{
    "birth_date": "1990-01-15",
    "birth_time": "14:30",
    "location": "Mumbai, India"
  }'
```

### Via Mobile App

1. Open app in simulator/device
2. Enter:
   - **Date:** 1990-01-15
   - **Time:** 14:30
   - **Location:** Mumbai, India
3. Tap "Calculate Chart"
4. View 16 planetary positions
5. Tap "Get Complete Analysis"

## Understanding the Output

### Chart Data Structure

```json
{
  "lagna": {
    "sign": "Taurus",
    "degree": 15.23,
    "formatted": "Taurus 15.23°"
  },
  "planets": [
    {
      "planet": "Sun",
      "symbol": "☀️",
      "sign": "Capricorn",
      "house": 9,
      "degree": 1.45,
      "dignity": "Neutral",
      "color": "⚫ BLACK",
      "retrograde": false
    },
    // ... 15 more planets
  ]
}
```

### Color Coding

- 🟡 **GOLD** - Exalted (maximum strength)
- 🟢 **GREEN** - Own sign, benefic
- 🔵 **CYAN** - Friendly sign
- ⚫ **BLACK** - Neutral
- 🔴 **RED** - Malefic, debilitated
- ⚪ **GRAY** - Combust, very weak

### The 16 Planets

**Traditional (Navagraha):**
1. ☀️ Sun - Ego, father, soul
2. 🌙 Moon - Mind, emotions, mother
3. ♂️ Mars - Energy, courage
4. ☿️ Mercury - Intelligence, communication
5. ♃ Jupiter - Wisdom, luck
6. ♀️ Venus - Love, beauty
7. ♄ Saturn - Karma, discipline
8. ☊ Rahu - Obsession, innovation
9. ☋ Ketu - Detachment, spirituality

**Outer Planets:**
10. ♅ Uranus - Revolution, sudden change
11. ♆ Neptune - Spirituality, illusion
12. ♇ Pluto - Transformation, power

**Trans-Neptunian Objects:**
13. ⚸ Planet X - Collective consciousness
14. ⚹ Planet Y - Spiritual evolution
15. ⚺ Planet Z - Universal awareness

**Healing Asteroid:**
16. ⚷ Chiron - Wounded healer

## Key Features

### 1. Chart Calculation
- Accurate planetary positions using Swiss Ephemeris
- Sidereal zodiac (Lahiri ayanamsa)
- All 16 celestial bodies calculated
- House cusps (Placidus system)

### 2. AI Analysis
- Complete chart overview
- Individual planet analysis
- House-by-house interpretation
- Life domain focus (career, relationships, etc.)
- Dasha period analysis
- Yoga identification

### 3. Modern Approach
- ✅ Scientific and psychological
- ✅ Self-awareness focused
- ✅ Practical guidance
- ❌ No superstition
- ❌ No gemstones
- ❌ No rituals

## Sample Queries

Try these with your chart:

```
"Give me a complete chart analysis"
"What does my Uranus placement mean?"
"Analyze my 10th house for career insights"
"What yogas are present in my chart?"
"Analyze my current Jupiter dasha period"
"How do the outer planets influence my chart?"
"What is my Chiron teaching me?"
```

## API Endpoints

### Calculate Chart
```http
POST /api/calculate-chart
{
  "birth_date": "1990-01-15",
  "birth_time": "14:30",
  "location": "Mumbai, India"
}
```

### Get Analysis
```http
POST /api/analyze
{
  "chart_data": {...},
  "query": "Analyze career prospects"
}
```

### Analyze Planet
```http
POST /api/analyze/planet/Uranus
{
  "chart_data": {...}
}
```

### Analyze House
```http
POST /api/analyze/house/10
{
  "chart_data": {...}
}
```

## MCP Tools (via Claude)

When MCP server is connected to Claude Desktop:

```
/analyze_complete_chart - Full chart reading
/analyze_planet Uranus - Deep planet analysis
/analyze_house 7 - House interpretation
/analyze_life_domain career - Domain focus
/identify_yogas - Find combinations
```

## Directory Structure

```
astrolife/
├── backend/                 # FastAPI + Swiss Ephemeris
│   ├── main.py             # API routes
│   ├── core/
│   │   └── chart_calculator.py  # 16-planet engine
│   └── requirements.txt
├── mcp-server/             # Claude MCP integration
│   ├── src/index.ts        # MCP server
│   └── package.json
├── mobile/                 # React Native app
│   ├── App.tsx             # Main UI
│   └── package.json
├── skillsets/              # AI analysis templates
│   ├── chart_overview.md   # Master skillset
│   ├── planet_*.md         # 16 planet skillsets
│   └── house_*.md          # 12 house skillsets
└── docs/
    └── greenstone-lobo-framework.md
```

## Common Issues

### Backend won't start
```bash
# Install Swiss Ephemeris
pip install pyswisseph --no-cache-dir

# Check Python version
python --version  # Should be 3.11+
```

### MCP server not connecting
```bash
# Check Node version
node --version  # Should be 18+

# Verify API key
echo $ANTHROPIC_API_KEY

# Restart Claude Desktop after config change
```

### Mobile app can't reach backend
```bash
# iOS Simulator: use localhost
const API_URL = 'http://localhost:8000/api';

# Android Emulator: use special IP
const API_URL = 'http://10.0.2.2:8000/api';

# Physical device: use computer's IP
const API_URL = 'http://192.168.1.x:8000/api';
```

## Next Steps

1. **Explore Skillsets:** Check `/skillsets` folder for analysis frameworks
2. **Customize Analysis:** Modify skillset `.md` files for your needs
3. **Add More Features:** Dasha calculator, transit tracking, compatibility
4. **Deploy:** Follow SETUP.md for production deployment

## Example Use Cases

### Personal Growth
"Analyze my chart for self-awareness and personal development"

### Career Guidance
"What does my 10th house and Saturn placement say about career?"

### Relationships
"Analyze my 7th house and Venus for relationship patterns"

### Timing
"What's happening in my current dasha period?"

### Spiritual Path
"Analyze 12th house, Ketu, and Neptune for spiritual insights"

## Resources

- **Framework Docs:** `/docs/greenstone-lobo-framework.md`
- **Skillsets:** `/skillsets/README.md`
- **Full Setup:** `/SETUP.md`
- **Swiss Ephemeris:** https://www.astro.com/swisseph/
- **MCP Protocol:** https://modelcontextprotocol.io/

## Philosophy (Greenstone Lobo Method)

> "Modern, scientific astrology not muddied by religious or superstitious bias. Based on 30 years of intense research. Provides deep insight into YOU."

**Principles:**
- Astronomy-based calculations
- Psychological interpretation
- Practical life guidance
- Self-awareness focus
- No magical thinking
- No remedial prescriptions
- Empowering, not deterministic

## Support

- 📖 Read full documentation in `/docs`
- 🐛 Report issues on GitHub
- 💡 Contribute skillsets
- ⭐ Star the project if useful

---

**Ready to explore your cosmic blueprint? Start calculating charts!** 🌟
