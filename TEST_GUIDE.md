# AstroLife - Complete Testing Guide

## 🚀 Quick Test (5 Minutes)

Let's test each component step by step!

## Step 1: Test Backend (Chart Calculator)

### 1.1 Install Dependencies

```bash
cd /Users/saprem.shah/src/github.com/saprem/astrolife/backend

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install fastapi uvicorn pydantic pydantic-settings pyswisseph pytz geopy
```

### 1.2 Test Chart Calculator Directly

Create a test file:

```bash
cat > test_calculator.py << 'EOF'
from datetime import datetime
from core.chart_calculator import ChartCalculator

print("🌟 Testing AstroLife 16-Planet Calculator\n")

# Create calculator
calculator = ChartCalculator()

# Test with sample birth data
birth_datetime = datetime(1990, 1, 15, 14, 30)  # Jan 15, 1990, 2:30 PM
latitude = 19.0760   # Mumbai
longitude = 72.8777

print("📊 Calculating birth chart for:")
print(f"   Date: {birth_datetime.strftime('%Y-%m-%d %H:%M')}")
print(f"   Location: Mumbai (Lat: {latitude}, Lon: {longitude})")
print("\n" + "="*70 + "\n")

# Calculate chart
chart = calculator.calculate_complete_chart(
    birth_datetime=birth_datetime,
    latitude=latitude,
    longitude=longitude,
    timezone_name="Asia/Kolkata"
)

# Display results
print("🔑 LAGNA (ASCENDANT)")
print(f"   {chart['lagna']['formatted']}\n")

print("⭐ 16 PLANETARY POSITIONS\n")
for i, planet in enumerate(chart['planets'], 1):
    if 'error' not in planet:
        retro = "℞" if planet['retrograde'] else ""
        print(f"{i:2d}. {planet['symbol']} {planet['planet']:12s} - "
              f"{planet['sign']:12s} {planet['degree']:6.2f}° - "
              f"House {planet['house']:2d} - {planet['color']} {retro}")
    else:
        print(f"{i:2d}. {planet['planet']:12s} - ERROR: {planet['error']}")

print("\n" + "="*70)
print("✅ Chart calculation successful!")
print(f"   Ayanamsa: {chart['ayanamsa']:.4f}°")
print(f"   System: {chart['chart_type']}")
EOF

# Run the test
python test_calculator.py
```

**Expected Output:**
```
🌟 Testing AstroLife 16-Planet Calculator

📊 Calculating birth chart for:
   Date: 1990-01-15 14:30
   Location: Mumbai (Lat: 19.076, Lon: 72.8777)

======================================================================

🔑 LAGNA (ASCENDANT)
   Taurus 15.23°

⭐ 16 PLANETARY POSITIONS

 1. ☀️ Sun          - Capricorn     1.45° - House  9 - ⚫ BLACK
 2. 🌙 Moon         - Pisces       12.34° - House 11 - 🟢 GREEN
 3. ♂️ Mars         - Sagittarius  23.45° - House  8 - ⚫ BLACK
 ...
 [All 16 planets listed]

======================================================================
✅ Chart calculation successful!
   Ayanamsa: 23.7654°
   System: 16-Planetary Sidereal (Greenstone Lobo Method)
```

### 1.3 Test Backend API

```bash
# Start the FastAPI server
python main.py
```

**In another terminal, test the API:**

```bash
# Test health endpoint
curl http://localhost:8000/

# Test chart calculation
curl -X POST http://localhost:8000/api/calculate-chart \
  -H "Content-Type: application/json" \
  -d '{
    "birth_date": "1990-01-15",
    "birth_time": "14:30",
    "location": "Mumbai, India"
  }'

# Test the test endpoint
curl http://localhost:8000/api/test-chart

# Test analysis types
curl http://localhost:8000/api/analysis-types
```

**Expected Response:**
```json
{
  "birth_info": {
    "datetime": "1990-01-15T14:30:00",
    "timezone": "Asia/Kolkata",
    "latitude": 19.076,
    "longitude": 72.8777
  },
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
      "color": "⚫ BLACK"
    },
    ... // All 16 planets
  ]
}
```

If you see this, **Backend is working! ✅**

---

## Step 2: Test MCP Server (Optional - for Claude Integration)

### 2.1 Setup

```bash
cd /Users/saprem.shah/src/github.com/saprem/astrolife/mcp-server

# Install Node dependencies
npm install

# Add your Anthropic API key
echo 'ANTHROPIC_API_KEY=sk-your-key-here' > .env

# Build TypeScript
npm run build
```

### 2.2 Test MCP Server

```bash
# Start the MCP server
npm run dev
```

**Expected Output:**
```
AstroLife MCP Server running on stdio
```

### 2.3 Configure Claude Desktop (Optional)

Edit `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "astrolife": {
      "command": "node",
      "args": ["/Users/saprem.shah/src/github.com/saprem/astrolife/mcp-server/dist/index.js"],
      "env": {
        "ANTHROPIC_API_KEY": "sk-your-key-here"
      }
    }
  }
}
```

Restart Claude Desktop and you'll see "astrolife" MCP server connected.

---

## Step 3: Test Mobile App

### 3.1 Setup

```bash
cd /Users/saprem.shah/src/github.com/saprem/astrolife/mobile

# Install dependencies
npm install

# Install Expo CLI globally (if not installed)
npm install -g expo-cli
```

### 3.2 Update API URL

Edit `mobile/App.tsx` line 19:

```typescript
const API_BASE_URL = 'http://localhost:8000/api';
// For iOS Simulator: 'http://localhost:8000/api'
// For Android Emulator: 'http://10.0.2.2:8000/api'
// For physical device: 'http://YOUR_COMPUTER_IP:8000/api'
```

### 3.3 Start the App

```bash
# Start Expo
npm start

# Options will appear:
# - Press 'i' for iOS Simulator
# - Press 'a' for Android Emulator
# - Press 'w' for Web Browser
# - Scan QR code with Expo Go app on phone
```

### 3.4 Test the App

1. **Input Screen:**
   - Enter Date: `1990-01-15`
   - Enter Time: `14:30`
   - Enter Location: `Mumbai, India`
   - Tap "Calculate Chart"

2. **Chart Screen:**
   - You should see all 16 planetary positions
   - Each planet shows: Symbol, Sign, House, Dignity color
   - Tap "Get Complete Analysis" (will show demo text without MCP)

3. **Analysis Screen:**
   - View the analysis
   - Go back to try other analysis types

---

## Quick Troubleshooting

### Backend Issues

**Problem:** `ModuleNotFoundError: No module named 'swisseph'`

```bash
pip install pyswisseph --no-cache-dir
```

**Problem:** `ModuleNotFoundError: No module named 'fastapi'`

```bash
pip install -r requirements.txt
```

**Problem:** Backend won't start

```bash
# Check if port 8000 is in use
lsof -i :8000

# Kill process if needed
kill -9 <PID>

# Or use different port
uvicorn main:app --port 8001
```

### MCP Server Issues

**Problem:** TypeScript errors

```bash
npm install --save-dev @types/node typescript
npm run build
```

**Problem:** Cannot find skillsets

Make sure you're running from the mcp-server directory, and the `../skillsets` path is correct.

### Mobile App Issues

**Problem:** Metro bundler won't start

```bash
npm start -- --reset-cache
```

**Problem:** Can't connect to backend

- iOS Simulator: Use `http://localhost:8000/api`
- Android Emulator: Use `http://10.0.2.2:8000/api`
- Physical Device: Use `http://192.168.x.x:8000/api` (your computer's IP)

**Problem:** Expo Go app can't scan QR

- Make sure phone and computer are on same WiFi
- Try tunnel mode: `npm start -- --tunnel`

---

## Manual Testing Checklist

### Backend API ✅

- [ ] Server starts without errors
- [ ] `GET /` returns status
- [ ] `GET /api/test-chart` returns sample chart
- [ ] `POST /api/calculate-chart` calculates chart
- [ ] All 16 planets present in response
- [ ] Lagna calculated correctly
- [ ] Color codes applied (Gold/Green/Cyan/Black/Red/Gray)
- [ ] Exaltation/debilitation detected

### Chart Calculator ✅

- [ ] Sun position calculated
- [ ] Moon position calculated
- [ ] Traditional 9 planets present
- [ ] Uranus, Neptune, Pluto positions
- [ ] Planet X, Y, Z positions
- [ ] Chiron position
- [ ] Retrograde detection works
- [ ] Nakshatra calculated
- [ ] House placement determined

### Mobile App ✅

- [ ] App starts without errors
- [ ] Input form accepts birth data
- [ ] Date/time validation works
- [ ] Location field accepts text
- [ ] "Calculate Chart" button works
- [ ] Chart screen displays 16 planets
- [ ] Color coding visible
- [ ] Analysis buttons work
- [ ] Navigation works

---

## Sample Test Data

Use these birth details for testing:

### Test Case 1: Morning Birth
```json
{
  "birth_date": "1990-01-15",
  "birth_time": "06:30",
  "location": "Mumbai, India"
}
```

### Test Case 2: Afternoon Birth
```json
{
  "birth_date": "1985-07-20",
  "birth_time": "14:30",
  "location": "New York, USA"
}
```

### Test Case 3: Evening Birth
```json
{
  "birth_date": "1995-03-10",
  "birth_time": "19:45",
  "location": "London, UK"
}
```

### Test Case 4: Midnight Birth
```json
{
  "birth_date": "2000-12-25",
  "birth_time": "00:00",
  "location": "Tokyo, Japan"
}
```

---

## Expected Planetary Ranges

When testing, verify planets are in valid ranges:

### Traditional Planets
- **Sun:** Moves ~1° per day
- **Moon:** Moves ~13° per day (fastest)
- **Mars:** Retrograde ~10% of time
- **Mercury:** Never more than 28° from Sun
- **Jupiter:** Retrograde ~4 months/year
- **Venus:** Never more than 47° from Sun
- **Saturn:** Moves slowly, ~0.1° per day

### Outer Planets
- **Uranus:** ~7 years per sign
- **Neptune:** ~14 years per sign
- **Pluto:** ~12-30 years per sign (varies)

### TNOs & Chiron
- **Planet X, Y, Z:** Very slow (decades per sign)
- **Chiron:** ~50 year cycle

---

## Performance Benchmarks

### Backend Response Times
- Chart calculation: < 100ms
- API response: < 200ms
- 16 planets: < 150ms

### Memory Usage
- Backend: ~50-100 MB
- MCP Server: ~30-50 MB
- Mobile App: ~100-150 MB

---

## Visual Testing

### Color Codes Should Appear As:
- 🟡 **GOLD** - Bright yellow/gold
- 🟢 **GREEN** - Bright green
- 🔵 **CYAN** - Bright cyan/light blue
- ⚫ **BLACK** - Gray/neutral
- 🔴 **RED** - Bright red
- ⚪ **GRAY** - Dim gray

### Mobile UI Elements:
- Dark background (#0a0a1a)
- Gold headers (#ffd700)
- White text on dark cards
- Rounded corners (10px)
- Clear planet symbols (☀️🌙♂️☿️♃♀️♄☊☋♅♆♇⚸⚹⚺⚷)

---

## Advanced Testing

### Test with Different Time Zones

```bash
curl -X POST http://localhost:8000/api/calculate-chart \
  -H "Content-Type: application/json" \
  -d '{
    "birth_date": "1990-01-15",
    "birth_time": "14:30",
    "location": "Mumbai, India",
    "timezone": "Asia/Kolkata"
  }'
```

### Test Edge Cases

1. **Midnight birth:** `"birth_time": "00:00"`
2. **Just before midnight:** `"birth_time": "23:59"`
3. **Noon:** `"birth_time": "12:00"`
4. **Different ayanamsas:** Modify calculator for Krishnamurti, Raman

### Verify Calculations

Compare results with:
- https://www.astro.com (for outer planets)
- https://www.astrosage.com (for traditional planets)
- Jagannatha Hora software (desktop)

---

## Success Criteria

✅ **Backend Working If:**
- Server starts on port 8000
- Test endpoint returns sample chart
- All 16 planets calculated
- No errors in console

✅ **Calculator Working If:**
- Traditional 9 planets present
- Uranus, Neptune, Pluto positions correct
- Planet X, Y, Z calculated (even if slow)
- Chiron position present
- Lagna matches other software (±1°)
- Houses calculated
- Colors applied based on dignity

✅ **Mobile App Working If:**
- UI renders correctly
- Form accepts input
- Chart displays after calculation
- 16 planets visible with data
- Navigation works smoothly

✅ **MCP Server Working If:**
- Starts without errors
- Loads skillsets from /skillsets
- Connects to Claude API (if key provided)
- Returns in Claude Desktop tools list

---

## Next Steps After Testing

Once everything works:

1. **Add More Skillsets**
   - Copy `skillsets/planet_uranus.md` template
   - Create files for remaining 15 planets
   - Create 12 house skillsets
   - Add domain skillsets

2. **Customize Analysis**
   - Edit existing skillsets
   - Add your own interpretations
   - Create custom analysis types

3. **Deploy to Production**
   - See SETUP.md for deployment guide
   - Deploy backend to Railway/Render
   - Build mobile app with EAS
   - Configure production MCP server

4. **Add Features**
   - Dasha calculator
   - Transit tracking
   - Compatibility analysis
   - PDF report generation
   - User authentication
   - Chart storage

---

## Getting Help

If you encounter issues:

1. **Check Logs**
   - Backend: Console output
   - MCP: stdio output
   - Mobile: Metro bundler output

2. **Verify Setup**
   - Python 3.11+ installed
   - Node.js 18+ installed
   - All dependencies installed
   - Correct directory paths

3. **Read Documentation**
   - SETUP.md - Detailed setup
   - QUICKSTART.md - Quick overview
   - PROJECT_SUMMARY.md - Architecture
   - ARCHITECTURE.md - System design

4. **Common Issues**
   - Swiss Ephemeris: `pip install pyswisseph --no-cache-dir`
   - Port conflicts: Change port or kill process
   - TypeScript errors: `npm run build`
   - Metro cache: `npm start -- --reset-cache`

---

**🎉 Happy Testing! You're about to explore cosmic patterns with 16 planets!** 🌟✨
