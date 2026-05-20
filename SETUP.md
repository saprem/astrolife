# AstroLife Setup Guide

Complete setup instructions for the AstroLife astrology application using Greenstone Lobo's 16-planetary system.

## System Overview

```
┌─────────────────┐
│  Mobile App     │  React Native/Expo
│  (iOS/Android)  │  User Interface
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│  Backend API    │  FastAPI/Python
│  (Chart Calc)   │  Swiss Ephemeris
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│  MCP Server     │  Node.js/TypeScript
│  (AI Analysis)  │  Claude Integration
└────────┬────────┘
         │
         ↓
┌─────────────────┐
│  Claude AI      │  Anthropic API
│  (Skillsets)    │  16-Planet Analysis
└─────────────────┘
```

## Prerequisites

### Required Software
- **Python 3.11+** (for backend)
- **Node.js 18+** (for MCP server)
- **npm or yarn** (package managers)
- **Expo CLI** (for mobile development)
- **PostgreSQL 14+** (optional, for user data)

### API Keys
- **Anthropic API Key** - Get from https://console.anthropic.com

## Installation Steps

### 1. Backend Setup (Python/FastAPI)

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download Swiss Ephemeris data (optional for better accuracy)
mkdir -p data/ephemeris
# Download from https://www.astro.com/swisseph/

# Create .env file
cat > .env << EOF
API_HOST=0.0.0.0
API_PORT=8000
ENVIRONMENT=development
MCP_SERVER_URL=http://localhost:3000
DATABASE_URL=postgresql://user:password@localhost/astrolife
EOF

# Test the backend
python main.py
# Should start on http://localhost:8000
```

**Test the API:**
```bash
curl http://localhost:8000/api/test-chart
```

### 2. MCP Server Setup (Node.js/TypeScript)

```bash
cd mcp-server

# Install dependencies
npm install

# Create .env file
cat > .env << EOF
ANTHROPIC_API_KEY=your_api_key_here
NODE_ENV=development
PORT=3000
EOF

# Build TypeScript
npm run build

# Start MCP server
npm run dev
# Server will listen on stdio (for MCP protocol)
```

**Configure MCP in Claude Desktop:**

Edit `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "astrolife": {
      "command": "node",
      "args": ["/path/to/astrolife/mcp-server/dist/index.js"],
      "env": {
        "ANTHROPIC_API_KEY": "your_api_key_here"
      }
    }
  }
}
```

### 3. Mobile App Setup (React Native/Expo)

```bash
cd mobile

# Install dependencies
npm install

# Update API configuration
# Edit mobile/App.tsx and update API_BASE_URL

# For iOS Simulator
npm run ios

# For Android Emulator
npm run android

# For web preview
npm run web

# For device testing
npm start
# Then scan QR code with Expo Go app
```

**Mobile App Configuration:**

Update `mobile/App.tsx`:
```typescript
const API_BASE_URL = 'http://your-backend-ip:8000/api';
// For iOS Simulator: http://localhost:8000/api
// For Android Emulator: http://10.0.2.2:8000/api
// For device: http://your-computer-ip:8000/api
```

## Project Structure

```
astrolife/
├── README.md                 # Project overview
├── SETUP.md                  # This file
├── docs/                     # Documentation
│   └── greenstone-lobo-framework.md
├── skillsets/                # Claude AI skillsets
│   ├── README.md
│   ├── chart_overview.md
│   ├── planet_uranus.md
│   ├── planet_*.md          # 16 planet skillsets
│   ├── house_*.md           # 12 house skillsets
│   └── domain_*.md          # Life domain skillsets
├── backend/                  # FastAPI backend
│   ├── main.py              # API entry point
│   ├── requirements.txt
│   ├── core/
│   │   ├── chart_calculator.py  # 16-planet calculations
│   │   └── dasha_calculator.py
│   └── .env
├── mcp-server/              # MCP server for Claude
│   ├── package.json
│   ├── tsconfig.json
│   ├── src/
│   │   └── index.ts         # MCP server implementation
│   └── .env
└── mobile/                  # React Native app
    ├── package.json
    ├── App.tsx              # Main app component
    └── app.json
```

## Running the Complete System

### Development Mode

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
python main.py
```

**Terminal 2 - MCP Server:**
```bash
cd mcp-server
npm run dev
```

**Terminal 3 - Mobile App:**
```bash
cd mobile
npm start
```

### Testing the Flow

1. **Test Backend Chart Calculation:**
```bash
curl -X POST http://localhost:8000/api/calculate-chart \
  -H "Content-Type: application/json" \
  -d '{
    "birth_date": "1990-01-15",
    "birth_time": "14:30",
    "location": "Mumbai, India"
  }'
```

2. **Test MCP Server:**
```bash
# MCP server runs on stdio, test via Claude Desktop
# Open Claude Desktop and verify "astrolife" MCP server is connected
```

3. **Test Mobile App:**
- Open app in simulator/device
- Enter birth details
- Calculate chart
- Request AI analysis

## Configuration

### Backend Configuration

**`backend/.env`:**
```env
# Server
API_HOST=0.0.0.0
API_PORT=8000
ENVIRONMENT=development

# MCP
MCP_SERVER_URL=http://localhost:3000

# Database (optional)
DATABASE_URL=postgresql://user:password@localhost/astrolife

# Swiss Ephemeris
EPHEMERIS_PATH=./data/ephemeris
AYANAMSA=LAHIRI

# CORS
ALLOWED_ORIGINS=*
```

### MCP Server Configuration

**`mcp-server/.env`:**
```env
# Anthropic
ANTHROPIC_API_KEY=your_api_key_here
ANTHROPIC_MODEL=claude-sonnet-4-20250514

# Server
NODE_ENV=development
PORT=3000

# Skillsets
SKILLSETS_DIR=../skillsets
```

### Mobile App Configuration

**`mobile/app.json`:**
```json
{
  "expo": {
    "name": "AstroLife",
    "slug": "astrolife",
    "version": "1.0.0",
    "orientation": "portrait",
    "icon": "./assets/icon.png",
    "splash": {
      "image": "./assets/splash.png",
      "resizeMode": "contain",
      "backgroundColor": "#0a0a1a"
    },
    "extra": {
      "apiUrl": "http://localhost:8000/api"
    }
  }
}
```

## Database Setup (Optional)

For storing user charts and analysis history:

```bash
# Install PostgreSQL
# Create database
createdb astrolife

# Run migrations
cd backend
alembic upgrade head
```

**Schema:**
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE birth_charts (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    birth_date DATE,
    birth_time TIME,
    location VARCHAR(255),
    latitude FLOAT,
    longitude FLOAT,
    chart_data JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE analyses (
    id SERIAL PRIMARY KEY,
    chart_id INTEGER REFERENCES birth_charts(id),
    query TEXT,
    analysis_type VARCHAR(100),
    result TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

## Deployment

### Backend Deployment (Railway/Render/Heroku)

1. **Prepare for deployment:**
```bash
cd backend
pip freeze > requirements.txt
```

2. **Add Procfile:**
```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

3. **Deploy to Railway:**
```bash
railway login
railway init
railway up
```

### MCP Server Deployment

MCP servers typically run locally or in trusted environments.
For production, consider:
- Running on secure internal network
- Using authentication tokens
- Implementing rate limiting

### Mobile App Deployment

**iOS (App Store):**
```bash
cd mobile
eas build --platform ios
eas submit --platform ios
```

**Android (Play Store):**
```bash
cd mobile
eas build --platform android
eas submit --platform android
```

## Troubleshooting

### Backend Issues

**Swiss Ephemeris errors:**
```bash
# Install Swiss Ephemeris properly
pip uninstall pyswisseph
pip install pyswisseph --no-cache-dir
```

**Timezone issues:**
```bash
pip install pytz tzdata
```

### MCP Server Issues

**TypeScript compilation errors:**
```bash
npm run build
# Check for type errors in src/index.ts
```

**Claude connection issues:**
- Verify `claude_desktop_config.json` path is correct
- Check API key is valid
- Restart Claude Desktop

### Mobile App Issues

**Metro bundler issues:**
```bash
npm start -- --reset-cache
```

**iOS simulator:**
```bash
xcode-select --install
pod install (in ios/ folder if exists)
```

**Android emulator:**
- Ensure Android Studio is installed
- Create AVD via Android Studio
- Check `ANDROID_HOME` environment variable

## API Documentation

Once backend is running, visit:
- **Interactive API docs:** http://localhost:8000/docs
- **OpenAPI schema:** http://localhost:8000/openapi.json

## MCP Tools Available

When MCP server is connected to Claude:

1. `analyze_complete_chart` - Full chart analysis
2. `analyze_planet` - Single planet deep dive
3. `analyze_house` - House analysis
4. `analyze_life_domain` - Career, relationships, etc.
5. `analyze_dasha_period` - Time period analysis
6. `identify_yogas` - Planetary combinations
7. `compatibility_analysis` - Relationship matching

## Support & Resources

### Documentation
- [Greenstone Lobo Framework](./docs/greenstone-lobo-framework.md)
- [Skillsets Guide](./skillsets/README.md)
- [Swiss Ephemeris Docs](https://www.astro.com/swisseph/)
- [MCP Protocol](https://modelcontextprotocol.io/)

### Greenstone Lobo Method
- Modern, scientific approach to Vedic astrology
- 16 planetary system (traditional + outer planets + TNOs)
- No superstition, no remedies, no gemstones
- Focus on self-awareness and psychological insights

### Community
- Report issues on GitHub
- Contribute skillsets
- Share chart interpretations

## Development Roadmap

- [ ] Complete all 16 planetary skillsets
- [ ] Implement all 12 house skillsets
- [ ] Add dasha calculation and interpretation
- [ ] Yoga identification algorithms
- [ ] Transit tracking
- [ ] Compatibility analysis
- [ ] User authentication
- [ ] Chart storage
- [ ] Analysis history
- [ ] PDF report generation
- [ ] Multi-language support

## License

MIT License - See LICENSE file

---

**Note:** This is an educational and self-awareness tool following Greenstone Lobo's scientific approach. Not for superstitious or fatalistic interpretations.
