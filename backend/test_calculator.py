#!/usr/bin/env python3
"""
Simple test script for AstroLife Chart Calculator
Tests the 16-planetary system without needing FastAPI
"""

from datetime import datetime
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from core.chart_calculator import ChartCalculator
    print("✅ Successfully imported ChartCalculator\n")
except ImportError as e:
    print(f"❌ Error importing ChartCalculator: {e}")
    print("\n🔧 Fix: Install dependencies:")
    print("   pip install pyswisseph pytz geopy")
    sys.exit(1)

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70 + "\n")

def print_section(title):
    """Print section title"""
    print(f"\n{title}")
    print("-" * 70)

def main():
    print_header("🌟 AstroLife 16-Planetary Chart Calculator Test")

    print("This test will calculate a birth chart with all 16 planets:")
    print("  • Traditional 9 (Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu)")
    print("  • Outer 3 (Uranus, Neptune, Pluto)")
    print("  • TNOs 3 (Planet X, Y, Z)")
    print("  • Chiron 1 (The Wounded Healer)")

    # Initialize calculator
    print("\n📊 Initializing Swiss Ephemeris...")
    try:
        calculator = ChartCalculator()
        print("✅ Calculator initialized successfully")
    except Exception as e:
        print(f"❌ Failed to initialize calculator: {e}")
        return

    # Test data
    birth_datetime = datetime(1990, 1, 15, 14, 30)
    latitude = 19.0760
    longitude = 72.8777
    location_name = "Mumbai, India"
    timezone = "Asia/Kolkata"

    print_section("📍 Birth Details")
    print(f"Date: {birth_datetime.strftime('%B %d, %Y')}")
    print(f"Time: {birth_datetime.strftime('%I:%M %p')}")
    print(f"Location: {location_name}")
    print(f"Coordinates: {latitude}°N, {longitude}°E")
    print(f"Timezone: {timezone}")

    # Calculate chart
    print_section("🔄 Calculating Chart")
    print("Please wait... calculating positions for 16 celestial bodies...")

    try:
        chart = calculator.calculate_complete_chart(
            birth_datetime=birth_datetime,
            latitude=latitude,
            longitude=longitude,
            timezone_name=timezone
        )
        print("✅ Chart calculation complete!")
    except Exception as e:
        print(f"❌ Error calculating chart: {e}")
        import traceback
        traceback.print_exc()
        return

    # Display Lagna
    print_section("🔑 LAGNA (ASCENDANT)")
    lagna = chart['lagna']
    print(f"Sign: {lagna['sign']}")
    print(f"Degree: {lagna['degree']:.2f}°")
    print(f"Full: {lagna['formatted']}")

    # Display Planets
    print_section("⭐ 16 PLANETARY POSITIONS")

    # Header
    print(f"{'#':<3} {'Symbol':<7} {'Planet':<12} {'Sign':<12} {'Degree':<8} "
          f"{'House':<6} {'Dignity':<18} {'Status'}")
    print("-" * 100)

    # Sort planets to show traditional first, then outer, then TNOs, then Chiron
    planet_order = [
        "Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn",
        "Rahu", "Ketu", "Uranus", "Neptune", "Pluto",
        "Planet X", "Planet Y", "Planet Z", "Chiron"
    ]

    planets_dict = {p['planet']: p for p in chart['planets'] if 'error' not in p}

    for i, planet_name in enumerate(planet_order, 1):
        if planet_name in planets_dict:
            planet = planets_dict[planet_name]

            # Format output
            symbol = planet['symbol']
            name = planet['planet']
            sign = planet['sign']
            degree = f"{planet['degree']:.2f}°"
            house = f"H{planet['house']}"
            dignity = planet['dignity']

            # Status (retrograde, color)
            status = ""
            if planet.get('retrograde'):
                status = "℞ Retrograde"

            # Color emoji
            color = planet['color']

            print(f"{i:<3} {symbol:<7} {name:<12} {sign:<12} {degree:<8} "
                  f"{house:<6} {dignity:<18} {status}")
            print(f"    Color: {color}")

    # Display Houses
    print_section("🏠 HOUSE CUSPS")
    print(f"{'House':<8} {'Sign':<12} {'Degree':<8}")
    print("-" * 30)

    for house in chart['houses'][:6]:  # Show first 6 houses
        print(f"{house['house_number']:<8} {house['sign']:<12} {house['degree']:.2f}°")
    print("... (showing 6 of 12 houses)")

    # Summary
    print_section("📋 CHART SUMMARY")
    print(f"Chart Type: {chart['chart_type']}")
    print(f"Ayanamsa: {chart['ayanamsa']:.4f}° (Lahiri)")
    print(f"Julian Day: {chart['birth_info']['julian_day']:.2f}")
    print(f"Total Planets Calculated: {len([p for p in chart['planets'] if 'error' not in p])}/16")

    # Check for errors
    errors = [p for p in chart['planets'] if 'error' in p]
    if errors:
        print_section("⚠️ CALCULATION WARNINGS")
        for planet in errors:
            print(f"❌ {planet['planet']}: {planet['error']}")

    # Color legend
    print_section("🌈 COLOR CODE LEGEND")
    print("🟡 GOLD  - Exalted (maximum strength)")
    print("🟢 GREEN - Benefic, own sign, well-placed")
    print("🔵 CYAN  - Friendly sign, good condition")
    print("⚫ BLACK - Neutral position")
    print("🔴 RED   - Malefic, challenging position")
    print("⚪ GRAY  - Debilitated, weak, combust")

    # Interpretation tips
    print_section("💡 QUICK INTERPRETATION TIPS")
    print("• LAGNA (Ascendant): Your approach to life and personality")
    print("• SUN: Ego, father, soul purpose, authority")
    print("• MOON: Mind, emotions, mother, public image")
    print("• OUTER PLANETS: Generational themes, evolution")
    print("• TNOs (X, Y, Z): Soul-level consciousness, collective patterns")
    print("• CHIRON: Your core wound and healing journey")

    print_header("✅ TEST COMPLETE!")
    print("Your 16-planetary chart has been successfully calculated!")
    print("\nNext steps:")
    print("  1. Start the backend API: python main.py")
    print("  2. Test via curl or Postman")
    print("  3. Connect mobile app")
    print("  4. Get AI analysis via MCP server")
    print("\nFor full setup instructions, see SETUP.md")
    print("For quick start, see QUICKSTART.md")
    print("For testing guide, see TEST_GUIDE.md")

    return chart

if __name__ == "__main__":
    try:
        chart = main()
    except KeyboardInterrupt:
        print("\n\n⚠️ Test interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
