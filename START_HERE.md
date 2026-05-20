# 🚀 START HERE - Test AstroLife in 3 Minutes!

## The Fastest Way to Test the App

### Option 1: Automated Install (Recommended)

Open Terminal and run:

```bash
cd /Users/saprem.shah/src/github.com/saprem/astrolife
./install.sh
```

This will:
- ✅ Check Python installation
- ✅ Create virtual environment
- ✅ Install all dependencies
- ✅ Run a test chart calculation
- ✅ Show you 16 planetary positions

---

### Option 2: Manual Step-by-Step

#### Step 1: Install Backend Dependencies (1 minute)

```bash
cd /Users/saprem.shah/src/github.com/saprem/astrolife/backend

# Create virtual environment
python3 -m venv venv

# Activate it (you'll see (venv) in your prompt)
source venv/bin/activate

# Install packages
pip install fastapi uvicorn pyswisseph pytz geopy pydantic
```

#### Step 2: Test Chart Calculator (30 seconds)

```bash
# Still in backend/ directory with venv activated
python test_calculator.py
```

**You should see:**
```
🌟 AstroLife 16-Planetary Chart Calculator Test
================================================================

📍 Birth Details
Date: January 15, 1990
Time: 02:30 PM
Location: Mumbai, India

🔑 LAGNA (ASCENDANT)
Sign: Taurus
Degree: 15.23°

⭐ 16 PLANETARY POSITIONS
#   Symbol  Planet       Sign         Degree   House  Dignity
------------------------------------------------------------------------
1   ☀️      Sun          Capricorn    1.45°    H9     Neutral
2   🌙      Moon         Pisces       12.34°   H11    Own Sign
3   ♂️      Mars         Sagittarius  23.45°   H8     Neutral
...
[All 16 planets listed]

✅ TEST COMPLETE!
```

If you see this, **it's working!** 🎉

#### Step 3: Start Backend API (30 seconds)

```bash
# Still in backend/ with venv activated
python main.py
```

**You should see:**
```
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
```

#### Step 4: Test the API (30 seconds)

Open a **NEW terminal window** and run:

```bash
# Test health endpoint
curl http://localhost:8000/

# Calculate a chart
curl -X POST http://localhost:8000/api/calculate-chart \
  -H "Content-Type: application/json" \
  -d '{
    "birth_date": "1990-01-15",
    "birth_time": "14:30",
    "location": "Mumbai, India"
  }'
```

**You should see JSON with all 16 planetary positions!**

---

## What You Just Tested

✅ **16-Planet Calculator**
- Traditional 9 planets (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu)
- Outer planets (Uranus, Neptune, Pluto)
- Trans-Neptunian objects (Planet X, Y, Z)
- Chiron (the wounded healer)

✅ **Features**
- Accurate Swiss Ephemeris calculations
- Sidereal zodiac (Lahiri ayanamsa)
- Exaltation/debilitation detection
- Color coding (Gold/Green/Cyan/Black/Red/Gray)
- House placement (Placidus system)
- Retrograde detection
- Nakshatra calculation

---

## Next Steps

### 1. Use the API

The backend is now running! You can:

**Calculate any birth chart:**
```bash
curl -X POST http://localhost:8000/api/calculate-chart \
  -H "Content-Type: application/json" \
  -d '{
    "birth_date": "YOUR-DATE",
    "birth_time": "YOUR-TIME",
    "location": "YOUR-LOCATION"
  }'
```

**Get analysis types:**
```bash
curl http://localhost:8000/api/analysis-types
```

**View API docs:**
Open browser: http://localhost:8000/docs

### 2. Test Mobile App (Optional)

```bash
cd /Users/saprem.shah/src/github.com/saprem/astrolife/mobile

# Install dependencies
npm install

# Start Expo
npm start

# Press 'i' for iOS or 'a' for Android
# Or scan QR with Expo Go app on your phone
```

### 3. Setup MCP Server for AI Analysis (Optional)

```bash
cd /Users/saprem.shah/src/github.com/saprem/astrolife/mcp-server

# Install dependencies
npm install

# Add your Anthropic API key
echo 'ANTHROPIC_API_KEY=your-key-here' > .env

# Build and run
npm run build
npm run dev
```

---

## Troubleshooting

### ❌ "Command not found: python3"

Install Python from python.org or:
```bash
brew install python3  # macOS
```

### ❌ "No module named 'swisseph'"

```bash
pip install pyswisseph --no-cache-dir
```

### ❌ "Port 8000 already in use"

```bash
# Kill the process using port 8000
lsof -i :8000
kill -9 <PID>
```

Or use a different port:
```bash
uvicorn main:app --port 8001
```

### ❌ Backend starts but no planets show

This usually means Swiss Ephemeris is not installed correctly:
```bash
pip uninstall pyswisseph
pip install pyswisseph --no-cache-dir
```

---

## Sample Birth Data for Testing

Try calculating charts for these:

1. **Morning birth:**
   - Date: 1990-01-15
   - Time: 06:30
   - Location: Mumbai, India

2. **Afternoon birth:**
   - Date: 1985-07-20
   - Time: 14:30
   - Location: New York, USA

3. **Evening birth:**
   - Date: 1995-03-10
   - Time: 19:45
   - Location: London, UK

4. **Midnight birth:**
   - Date: 2000-12-25
   - Time: 00:00
   - Location: Tokyo, Japan

---

## Understanding the Output

### Color Codes
- 🟡 **GOLD** - Exalted (strongest position)
- 🟢 **GREEN** - Benefic, own sign
- 🔵 **CYAN** - Friendly sign
- ⚫ **BLACK** - Neutral
- 🔴 **RED** - Malefic, challenging
- ⚪ **GRAY** - Debilitated (weakest)

### Key Terms
- **Lagna (Ascendant):** Your rising sign, how you approach life
- **House:** 12 sectors of the chart (1st = self, 7th = partnerships, 10th = career)
- **Dignity:** Planet's strength based on sign placement
- **Retrograde (℞):** Planet appears to move backward

---

## More Information

📖 **Full Documentation:**
- `TEST_GUIDE.md` - Complete testing guide with all test cases
- `QUICKSTART.md` - Detailed quick start
- `SETUP.md` - Full setup instructions
- `ARCHITECTURE.md` - System architecture
- `PROJECT_SUMMARY.md` - Complete project overview
- `docs/greenstone-lobo-framework.md` - Methodology (5000+ words)

🎯 **API Documentation:**
- Interactive: http://localhost:8000/docs
- OpenAPI: http://localhost:8000/openapi.json

📚 **Skillsets:**
- `skillsets/chart_overview.md` - Master analysis framework
- `skillsets/planet_uranus.md` - Example planet analysis
- Framework for 40+ more skillsets

---

## Quick Reference

### Backend Commands
```bash
# Activate venv
source venv/bin/activate

# Start server
python main.py

# Test calculator
python test_calculator.py

# Stop server
Ctrl+C
```

### API Endpoints
```
GET  /                         - Health check
GET  /api/test-chart          - Sample chart
POST /api/calculate-chart     - Calculate birth chart
POST /api/analyze             - Get AI analysis
GET  /api/analysis-types      - List analysis options
```

### Test the API
```bash
# Health check
curl http://localhost:8000/

# Test chart
curl http://localhost:8000/api/test-chart

# Calculate chart
curl -X POST http://localhost:8000/api/calculate-chart \
  -H "Content-Type: application/json" \
  -d '{"birth_date":"1990-01-15","birth_time":"14:30","location":"Mumbai, India"}'
```

---

## Success Checklist

After running the test, you should have:

- [x] Backend running on port 8000
- [x] Test calculator showing 16 planets
- [x] Lagna (Ascendant) calculated
- [x] All planets with signs and houses
- [x] Color codes applied
- [x] Exaltation/debilitation detected
- [x] API responding to requests

If all checked, **you're ready to go!** 🚀

---

## What This App Does

🌟 **Calculates birth charts** with 16 celestial bodies (most comprehensive!)

🤖 **AI-powered analysis** via Claude (when MCP server connected)

📱 **Mobile app** for iOS/Android (React Native/Expo)

🔮 **Modern approach** based on Greenstone Lobo's 30-year methodology:
- Scientific, not superstitious
- Psychological insights
- No gemstones or rituals
- Self-awareness focused

---

**🎉 Congratulations! You've successfully tested the AstroLife 16-planetary system!**

Ready to explore the cosmos? Start calculating charts and discover cosmic patterns! 🌌✨

---

**Need Help?**
- Read `TEST_GUIDE.md` for complete testing guide
- Check `SETUP.md` for detailed setup
- See `PROJECT_SUMMARY.md` for architecture
