# 📱 Mobile App Installation & UI Guide

## 🚀 Quick Install on Your Phone (5 Minutes)

### Prerequisites
- Smartphone (iPhone or Android)
- Same WiFi as your computer
- Backend server running

---

## Step-by-Step Installation

### 1. Install Expo Go App

**On iPhone:**
- Open **App Store**
- Search for **"Expo Go"**
- Tap **Install**
- Wait for download

**On Android:**
- Open **Google Play Store**
- Search for **"Expo Go"**
- Tap **Install**
- Wait for download

---

### 2. Start Backend Server

On your computer, open Terminal:

```bash
cd /Users/saprem.shah/src/github.com/saprem/astrolife/backend
source venv/bin/activate
python main.py
```

Keep this running! You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

---

### 3. Start Mobile App Development Server

Open a **NEW terminal window**:

```bash
cd /Users/saprem.shah/src/github.com/saprem/astrolife/mobile
npm start
```

You'll see:
```
Metro waiting on exp://10.206.82.224:8081

› Press i │ open iOS simulator
› Press a │ open Android emulator
› Press w │ open web

› Scan the QR code above with Expo Go (Android) or the Camera app (iOS)
```

---

### 4. Connect Your Phone

**On iPhone:**
1. Open the **Camera** app (not Expo Go!)
2. Point camera at the **QR code** on your computer screen
3. A notification will pop up: "Open in Expo Go"
4. Tap it
5. App loads in Expo Go! 🎉

**On Android:**
1. Open **Expo Go** app
2. Tap **"Scan QR Code"** button
3. Point camera at the **QR code** on your computer screen
4. App loads automatically! 🎉

**Important:** Phone and computer must be on the **same WiFi network**!

---

## 🎨 UI Overview

### Screen 1: Birth Data Input

```
┌─────────────────────────────────────┐
│                                     │
│        🌟 AstroLife                 │
│   16-Planetary Vedic Astrology      │
│    Greenstone Lobo Method           │
│                                     │
│  ┌───────────────────────────────┐  │
│  │ Birth Date                    │  │
│  │ YYYY-MM-DD (e.g., 1990-01-15)│  │
│  └───────────────────────────────┘  │
│                                     │
│  ┌───────────────────────────────┐  │
│  │ Birth Time                    │  │
│  │ HH:MM (e.g., 14:30)          │  │
│  └───────────────────────────────┘  │
│                                     │
│  ┌───────────────────────────────┐  │
│  │ Birth Location                │  │
│  │ City, Country                 │  │
│  └───────────────────────────────┘  │
│                                     │
│  ┌───────────────────────────────┐  │
│  │    Calculate Chart  📊         │  │
│  └───────────────────────────────┘  │
│                                     │
│  16 Planetary System:               │
│  ☀️ Sun, 🌙 Moon, ♂️ Mars...       │
│  ♅ Uranus, ♆ Neptune, ♇ Pluto     │
│  ⚸ Planet X, ⚹ Y, ⚺ Z, ⚷ Chiron  │
│                                     │
└─────────────────────────────────────┘
```

**Design:**
- Dark background (#0a0a1a - deep space black)
- Gold title (#ffd700)
- White text on dark cards
- Rounded corners
- Clean, modern typography
- Planetary symbols displayed

---

### Screen 2: Chart Display

```
┌─────────────────────────────────────┐
│  📊 Your Birth Chart        [← Back]│
│                                     │
│  🔑 LAGNA (ASCENDANT)               │
│  ┌───────────────────────────────┐  │
│  │ Taurus 15.23°                 │  │
│  └───────────────────────────────┘  │
│                                     │
│  ⭐ 16 PLANETARY POSITIONS          │
│  ┌───────────────────────────────┐  │
│  │ ☀️ Sun                         │  │
│  │ Capricorn • H9 • ⚫ Neutral   │  │
│  └───────────────────────────────┘  │
│  ┌───────────────────────────────┐  │
│  │ 🌙 Moon                        │  │
│  │ Pisces • H11 • 🟢 Exalted    │  │
│  └───────────────────────────────┘  │
│  ┌───────────────────────────────┐  │
│  │ ♂️ Mars                         │  │
│  │ Sagittarius • H8 • ⚫ Neutral │  │
│  └───────────────────────────────┘  │
│  ... (scrollable list)              │
│  ┌───────────────────────────────┐  │
│  │ ♅ Uranus                       │  │
│  │ Capricorn • H9 • 🔵 Friendly │  │
│  └───────────────────────────────┘  │
│  ┌───────────────────────────────┐  │
│  │ ⚷ Chiron                       │  │
│  │ Cancer • H3 • 🔴 Debilitated │  │
│  └───────────────────────────────┘  │
│                                     │
│  ┌───────────────────────────────┐  │
│  │  Get Complete Analysis 🤖     │  │
│  └───────────────────────────────┘  │
│  ┌───────────────────────────────┐  │
│  │  Career Analysis 💼           │  │
│  └───────────────────────────────┘  │
│  ┌───────────────────────────────┐  │
│  │  Relationship Analysis ❤️      │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
```

**Features:**
- Scrollable list of all 16 planets
- Each planet card shows:
  - Symbol (☀️🌙♂️☿️♃♀️♄☊☋♅♆♇⚸⚹⚺⚷)
  - Planet name
  - Sign placement
  - House number (H1-H12)
  - Color-coded dignity
- Analysis action buttons
- Clean card-based layout

---

### Screen 3: AI Analysis

```
┌─────────────────────────────────────┐
│  🔮 AI Analysis      [← Back to Chart]│
│                                     │
│  ┌───────────────────────────────┐  │
│  │                               │  │
│  │  🌟 BIRTH CHART ANALYSIS      │  │
│  │                               │  │
│  │  Based on the 16-planetary    │  │
│  │  system, your chart reveals:  │  │
│  │                               │  │
│  │  📍 LAGNA & CORE IDENTITY     │  │
│  │  Your Taurus ascendant        │  │
│  │  shapes how you approach      │  │
│  │  life...                      │  │
│  │                               │  │
│  │  ☀️ PLANETARY HIGHLIGHTS      │  │
│  │  - Strong placements...       │  │
│  │  - Challenging placements...  │  │
│  │  - Outer planets reveal...    │  │
│  │                               │  │
│  │  ⏰ CURRENT PERIOD            │  │
│  │  Your current dasha...        │  │
│  │                               │  │
│  │  💪 STRENGTHS                 │  │
│  │  Well-placed planets...       │  │
│  │                               │  │
│  │  🎓 GROWTH AREAS              │  │
│  │  Afflicted planets...         │  │
│  │                               │  │
│  │  (Scrollable content)         │  │
│  │                               │  │
│  └───────────────────────────────┘  │
│                                     │
│  ┌───────────────────────────────┐  │
│  │    Back to Chart              │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
```

**Features:**
- Full-screen scrollable text
- Formatted analysis with sections
- Emoji markers for easy scanning
- Clean typography
- Back navigation

---

## 🌈 Color Scheme

### Background Colors
- **Primary Background:** `#0a0a1a` (Deep space black)
- **Card Background:** `#1a1a2e` (Dark navy)
- **Input Background:** `#1a1a2e` with `#2a2a3e` border

### Text Colors
- **Titles:** `#ffd700` (Gold)
- **Primary Text:** `#ffffff` (White)
- **Secondary Text:** `#cccccc` (Light gray)
- **Tertiary Text:** `#888888` (Gray)

### Button Colors
- **Primary Button:** `#4a9eff` (Bright blue)
- **Secondary Button:** `#6b46c1` (Purple)
- **Text on Buttons:** `#ffffff` (White)

### Status Colors (Planetary Dignities)
- 🟡 **Gold** (`#ffd700`) - Exalted
- 🟢 **Green** (`#4ade80`) - Benefic
- 🔵 **Cyan** (`#22d3ee`) - Friendly
- ⚫ **Black** (`#888888`) - Neutral
- 🔴 **Red** (`#ef4444`) - Malefic
- ⚪ **Gray** (`#6b7280`) - Weak

---

## 📱 UI Features

### Input Screen
- ✅ Clean, minimal design
- ✅ Large touch targets
- ✅ Helpful placeholder text
- ✅ Validation on submit
- ✅ Info section about 16 planets
- ✅ Dark theme (easy on eyes)

### Chart Screen
- ✅ Scrollable list
- ✅ Color-coded strengths
- ✅ All 16 planets displayed
- ✅ Clear symbology
- ✅ Multiple analysis options
- ✅ Easy navigation

### Analysis Screen
- ✅ Readable text formatting
- ✅ Section headers
- ✅ Scroll support
- ✅ Back navigation
- ✅ Clean presentation

---

## 🎯 User Flow

```
1. Launch App
   ↓
2. Enter Birth Details
   - Date (YYYY-MM-DD)
   - Time (HH:MM)
   - Location (City, Country)
   ↓
3. Tap "Calculate Chart"
   ↓
4. Backend API Calculates 16 Planets
   ↓
5. View Chart Screen
   - See Lagna
   - See all 16 planetary positions
   - Color-coded dignities
   ↓
6. Tap Analysis Button
   ↓
7. View AI Analysis
   - Complete overview
   - Or specific domain (career, relationships, etc.)
   ↓
8. Back to Chart or Input for New Chart
```

---

## 🔧 Customization Options

You can customize the app by editing `mobile/App.tsx`:

### Change Colors
```typescript
const styles = StyleSheet.create({
  // Change primary color
  primaryButton: {
    backgroundColor: '#4a9eff', // Your color here
  },

  // Change title color
  title: {
    color: '#ffd700', // Your color here
  },
});
```

### Change API URL
```typescript
// For different environments
const API_BASE_URL =
  Platform.OS === 'ios'
    ? 'http://localhost:8000/api'          // iOS Simulator
    : Platform.OS === 'android'
    ? 'http://10.0.2.2:8000/api'           // Android Emulator
    : 'http://10.206.82.224:8000/api';     // Physical Device
```

---

## 📸 Real Usage Example

### Step 1: Enter Your Birth Data
```
Date: 1990-01-15
Time: 14:30
Location: Mumbai, India
[Tap Calculate Chart]
```

### Step 2: View Results
You'll see:
- **Lagna:** Taurus 15.23°
- **16 Planets** with colors:
  - ☀️ Sun in Capricorn (H9) ⚫ Neutral
  - 🌙 Moon in Pisces (H11) 🟢 Exalted
  - ♂️ Mars in Sagittarius (H8) ⚫ Neutral
  - ☿️ Mercury in Capricorn (H9) ⚫ Neutral
  - ♃ Jupiter in Gemini (H2) 🔴 Debilitated
  - ♀️ Venus in Aquarius (H10) ⚫ Neutral
  - ♄ Saturn in Capricorn (H9) 🟢 Own Sign
  - ☊ Rahu in Aquarius (H10) 🟢 Strong
  - ☋ Ketu in Leo (H4) ⚫ Neutral
  - ♅ Uranus in Capricorn (H9) 🔵 Friendly
  - ♆ Neptune in Capricorn (H9) ⚫ Neutral
  - ♇ Pluto in Scorpio (H7) 🟢 Own Sign
  - ⚸ Planet X (calculated)
  - ⚹ Planet Y (calculated)
  - ⚺ Planet Z (calculated)
  - ⚷ Chiron (calculated)

### Step 3: Get Analysis
Tap "Get Complete Analysis" to see:
- Your core identity
- Strengths and challenges
- Life themes
- Current period insights
- Practical guidance

---

## 🚨 Troubleshooting

### App Won't Load
**Problem:** QR code doesn't work

**Solutions:**
1. Make sure phone and computer are on **same WiFi**
2. Restart the Metro bundler: `npm start -- --reset-cache`
3. Try tunnel mode: `npm start -- --tunnel`

### Can't Connect to Backend
**Problem:** "Network Error" or "Failed to calculate"

**Solutions:**
1. Make sure backend is running: `python main.py`
2. Check API URL in `App.tsx` matches your computer's IP
3. Try accessing `http://10.206.82.224:8000` in phone's browser
4. Make sure firewall allows connections on port 8000

### App Crashes
**Problem:** App closes unexpectedly

**Solutions:**
1. Check Metro bundler for errors
2. Restart Expo Go app
3. Clear Expo Go cache
4. Reinstall Expo Go app

---

## 🎉 Tips for Best Experience

1. **Good WiFi Connection:** Ensure stable connection
2. **Keep Backend Running:** Don't close the terminal
3. **Portrait Mode:** App designed for portrait orientation
4. **Scroll to See All:** 16 planets require scrolling
5. **Try Different Charts:** Calculate for family/friends

---

## 📱 Alternative: Run on Simulator/Emulator

### iOS Simulator (Mac only)
```bash
cd mobile
npm start
# Press 'i' to open in iOS Simulator
```

### Android Emulator
```bash
cd mobile
npm start
# Press 'a' to open in Android Emulator
```

### Web Browser
```bash
cd mobile
npm start
# Press 'w' to open in browser
```

---

## 🌟 What Makes This UI Special

1. **Dark Theme** - Easy on eyes for star gazing 🌙
2. **16 Planets** - Most comprehensive system 🌟
3. **Color Coding** - Instant visual feedback 🌈
4. **Clean Design** - No clutter, focus on data 🎯
5. **One-Tap Analysis** - Quick AI insights 🤖
6. **Responsive** - Works on all screen sizes 📱
7. **Fast** - Smooth scrolling and navigation ⚡
8. **Intuitive** - Easy to use for anyone 👍

---

## 📚 Next Steps

1. **Launch the app** following steps above
2. **Calculate your chart** with real birth data
3. **Explore all 16 planets** and their colors
4. **Try different analysis types**
5. **Share with friends** and calculate their charts
6. **Customize** colors and styling if desired

---

**🎉 Enjoy exploring your cosmic blueprint with all 16 planetary bodies!** 🌟✨

---

*For technical issues, see TEST_GUIDE.md or SETUP.md*
