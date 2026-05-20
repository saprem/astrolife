"""
AstroLife Chart Calculator
Comprehensive birth chart calculation using Swiss Ephemeris
Implements Greenstone Lobo's 16-planetary system
"""

import swisseph as swe
from datetime import datetime
from typing import Dict, List, Tuple, Optional
import pytz
from geopy.geocoders import Nominatim
from enum import Enum


class Planet(Enum):
    """16 Planetary Bodies - Greenstone Lobo System"""
    # Traditional Navagraha
    SUN = (0, "Sun", "☀️", "Ego, Father, Soul")
    MOON = (1, "Moon", "🌙", "Mind, Mother, Emotions")
    MARS = (4, "Mars", "♂️", "Energy, Courage, Action")
    MERCURY = (2, "Mercury", "☿️", "Intelligence, Communication")
    JUPITER = (5, "Jupiter", "♃", "Wisdom, Luck, Expansion")
    VENUS = (3, "Venus", "♀️", "Love, Beauty, Relationships")
    SATURN = (6, "Saturn", "♄", "Karma, Discipline, Structure")
    RAHU = (11, "Rahu", "☊", "Obsession, Innovation, Future")  # True Node
    KETU = (12, "Ketu", "☋", "Detachment, Spirituality, Past")  # South Node

    # Modern Outer Planets
    URANUS = (7, "Uranus", "♅", "Revolution, Change, Technology")
    NEPTUNE = (8, "Neptune", "♆", "Spirituality, Illusion, Dreams")
    PLUTO = (9, "Pluto", "♇", "Transformation, Power, Rebirth")

    # Trans-Neptunian Objects
    PLANET_X = (55565, "Planet X", "⚸", "Collective Consciousness")  # 2007 RH283
    PLANET_Y = (26308, "Planet Y", "⚹", "Spiritual Evolution")  # 1999 JV127
    PLANET_Z = (225088, "Planet Z", "⚺", "Universal Awareness")  # 2008 FC76

    # Healing Asteroid
    CHIRON = (15, "Chiron", "⚷", "Wounded Healer, Teacher")

    def __init__(self, swiss_id: int, name: str, symbol: str, meaning: str):
        self.swiss_id = swiss_id
        self.planet_name = name
        self.symbol = symbol
        self.meaning = meaning


class ZodiacSign(Enum):
    """12 Zodiac Signs"""
    ARIES = (0, "Aries", "♈", "Fire", "Cardinal")
    TAURUS = (1, "Taurus", "♉", "Earth", "Fixed")
    GEMINI = (2, "Gemini", "♊", "Air", "Mutable")
    CANCER = (3, "Cancer", "♋", "Water", "Cardinal")
    LEO = (4, "Leo", "♌", "Fire", "Fixed")
    VIRGO = (5, "Virgo", "♍", "Earth", "Mutable")
    LIBRA = (6, "Libra", "♎", "Air", "Cardinal")
    SCORPIO = (7, "Scorpio", "♏", "Water", "Fixed")
    SAGITTARIUS = (8, "Sagittarius", "♐", "Fire", "Mutable")
    CAPRICORN = (9, "Capricorn", "♑", "Earth", "Cardinal")
    AQUARIUS = (10, "Aquarius", "♒", "Air", "Fixed")
    PISCES = (11, "Pisces", "♓", "Water", "Mutable")

    def __init__(self, num: int, name: str, symbol: str, element: str, mode: str):
        self.number = num
        self.sign_name = name
        self.symbol = symbol
        self.element = element
        self.mode = mode


class House(Enum):
    """12 Houses of Birth Chart"""
    FIRST = (1, "Self & Identity", "Personality, Body, Life Path")
    SECOND = (2, "Wealth & Family", "Money, Speech, Values")
    THIRD = (3, "Communication", "Siblings, Courage, Media")
    FOURTH = (4, "Home & Mother", "Emotions, Property, Comfort")
    FIFTH = (5, "Creativity & Children", "Romance, Intelligence, Past Karma")
    SIXTH = (6, "Health & Service", "Enemies, Debt, Daily Work")
    SEVENTH = (7, "Partnership", "Marriage, Business, Spouse")
    EIGHTH = (8, "Transformation", "Crisis, Occult, Inheritance")
    NINTH = (9, "Dharma & Luck", "Father, Philosophy, Higher Education")
    TENTH = (10, "Career & Status", "Reputation, Authority, Public Life")
    ELEVENTH = (11, "Gains & Network", "Income, Friends, Hopes")
    TWELFTH = (12, "Liberation", "Losses, Subconscious, Foreign, Moksha")

    def __init__(self, num: int, name: str, meaning: str):
        self.number = num
        self.house_name = name
        self.meaning = meaning


class ChartCalculator:
    """Main chart calculation engine"""

    # Ayanamsa (Precession correction for Vedic/Sidereal)
    AYANAMSA = swe.SIDM_LAHIRI  # Lahiri ayanamsa (most common)

    # Exaltation degrees - All 16 planets
    EXALTATIONS = {
        # Traditional planets
        Planet.SUN: (ZodiacSign.ARIES, 10),
        Planet.MOON: (ZodiacSign.TAURUS, 3),
        Planet.MARS: (ZodiacSign.CAPRICORN, 28),
        Planet.MERCURY: (ZodiacSign.VIRGO, 15),
        Planet.JUPITER: (ZodiacSign.CANCER, 5),
        Planet.VENUS: (ZodiacSign.PISCES, 27),
        Planet.SATURN: (ZodiacSign.LIBRA, 20),
        Planet.RAHU: (ZodiacSign.GEMINI, 15),  # Modern interpretation
        Planet.KETU: (ZodiacSign.SAGITTARIUS, 15),  # Modern interpretation
        # Outer planets
        Planet.URANUS: (ZodiacSign.SCORPIO, 15),  # Transformation through innovation
        Planet.NEPTUNE: (ZodiacSign.PISCES, 15),  # Own sign - spiritual transcendence
        Planet.PLUTO: (ZodiacSign.LEO, 15),  # Transformative power
        # Trans-Neptunian objects
        Planet.PLANET_X: (ZodiacSign.AQUARIUS, 15),  # Collective consciousness
        Planet.PLANET_Y: (ZodiacSign.PISCES, 15),  # Spiritual evolution
        Planet.PLANET_Z: (ZodiacSign.SAGITTARIUS, 15),  # Universal wisdom
        # Chiron
        Planet.CHIRON: (ZodiacSign.SAGITTARIUS, 15),  # Healing through wisdom
    }

    # Debilitation (opposite of exaltation)
    DEBILITATIONS = {
        # Traditional planets
        Planet.SUN: (ZodiacSign.LIBRA, 10),
        Planet.MOON: (ZodiacSign.SCORPIO, 3),
        Planet.MARS: (ZodiacSign.CANCER, 28),
        Planet.MERCURY: (ZodiacSign.PISCES, 15),
        Planet.JUPITER: (ZodiacSign.CAPRICORN, 5),
        Planet.VENUS: (ZodiacSign.VIRGO, 27),
        Planet.SATURN: (ZodiacSign.ARIES, 20),
        Planet.RAHU: (ZodiacSign.SAGITTARIUS, 15),
        Planet.KETU: (ZodiacSign.GEMINI, 15),
        # Outer planets
        Planet.URANUS: (ZodiacSign.TAURUS, 15),  # Resistance to change
        Planet.NEPTUNE: (ZodiacSign.VIRGO, 15),  # Confusion in details
        Planet.PLUTO: (ZodiacSign.AQUARIUS, 15),  # Power struggles
        # Trans-Neptunian objects
        Planet.PLANET_X: (ZodiacSign.LEO, 15),  # Ego blocks collective consciousness
        Planet.PLANET_Y: (ZodiacSign.VIRGO, 15),  # Over-analysis blocks spiritual flow
        Planet.PLANET_Z: (ZodiacSign.GEMINI, 15),  # Scattered universal wisdom
        # Chiron
        Planet.CHIRON: (ZodiacSign.GEMINI, 15),  # Communication wounds
    }

    # Own signs (rulership) - All 16 planets
    OWN_SIGNS = {
        # Traditional rulerships
        Planet.SUN: [ZodiacSign.LEO],
        Planet.MOON: [ZodiacSign.CANCER],
        Planet.MARS: [ZodiacSign.ARIES, ZodiacSign.SCORPIO],
        Planet.MERCURY: [ZodiacSign.GEMINI, ZodiacSign.VIRGO],
        Planet.JUPITER: [ZodiacSign.SAGITTARIUS, ZodiacSign.PISCES],
        Planet.VENUS: [ZodiacSign.TAURUS, ZodiacSign.LIBRA],
        Planet.SATURN: [ZodiacSign.CAPRICORN, ZodiacSign.AQUARIUS],
        # Modern rulerships
        Planet.RAHU: [ZodiacSign.AQUARIUS],  # Co-rules with Saturn/Uranus
        Planet.KETU: [ZodiacSign.SCORPIO],   # Co-rules with Mars/Pluto
        Planet.URANUS: [ZodiacSign.AQUARIUS],  # Modern ruler
        Planet.NEPTUNE: [ZodiacSign.PISCES],   # Modern ruler
        Planet.PLUTO: [ZodiacSign.SCORPIO],    # Modern ruler
        # TNO affinities
        Planet.PLANET_X: [ZodiacSign.AQUARIUS],  # Collective consciousness
        Planet.PLANET_Y: [ZodiacSign.PISCES],  # Spiritual unity
        Planet.PLANET_Z: [ZodiacSign.SAGITTARIUS],  # Universal truth
        # Chiron
        Planet.CHIRON: [ZodiacSign.VIRGO],  # Alternative healing
    }

    def __init__(self):
        """Initialize Swiss Ephemeris"""
        # Set ephemeris path (uses default if not set)
        swe.set_ephe_path(None)
        # Set sidereal mode for Vedic astrology
        swe.set_sid_mode(self.AYANAMSA)

    def get_location_coordinates(self, location_name: str) -> Tuple[float, float, str]:
        """
        Get latitude and longitude from location name
        Returns: (latitude, longitude, timezone_name)
        """
        try:
            geolocator = Nominatim(user_agent="astrolife")
            location = geolocator.geocode(location_name)
            if location:
                lat, lon = location.latitude, location.longitude
                # Get timezone (simplified - in production use timezonefinder)
                tz = pytz.timezone('UTC')  # Default, should be location-specific
                return lat, lon, str(tz)
            else:
                raise ValueError(f"Location '{location_name}' not found")
        except Exception as e:
            raise ValueError(f"Error geocoding location: {str(e)}")

    def calculate_julian_day(
        self,
        year: int,
        month: int,
        day: int,
        hour: int,
        minute: int,
        timezone_offset: float = 0
    ) -> float:
        """Calculate Julian Day for given date/time"""
        # Adjust for timezone
        ut_hour = hour - timezone_offset
        time_decimal = ut_hour + minute / 60.0

        jd = swe.julday(year, month, day, time_decimal)
        return jd

    def calculate_ascendant(
        self,
        julian_day: float,
        latitude: float,
        longitude: float
    ) -> Dict:
        """Calculate Lagna (Ascendant)"""
        # Calculate houses using Placidus system
        cusps, ascmc = swe.houses(julian_day, latitude, longitude, b'P')

        # Ascendant is first element of ascmc array
        asc_longitude = ascmc[0]

        # Convert to sidereal
        ayanamsa = swe.get_ayanamsa(julian_day)
        asc_sidereal = (asc_longitude - ayanamsa) % 360

        # Determine sign and degree
        sign_num = int(asc_sidereal / 30)
        degree = asc_sidereal % 30

        signs = list(ZodiacSign)
        ascendant_sign = signs[sign_num]

        return {
            "longitude": asc_sidereal,
            "sign": ascendant_sign.sign_name,
            "sign_num": sign_num,
            "degree": degree,
            "symbol": ascendant_sign.symbol,
            "formatted": f"{ascendant_sign.sign_name} {degree:.2f}°"
        }

    def calculate_house_cusps(
        self,
        julian_day: float,
        latitude: float,
        longitude: float
    ) -> List[Dict]:
        """Calculate all 12 house cusps"""
        cusps, ascmc = swe.houses(julian_day, latitude, longitude, b'P')
        ayanamsa = swe.get_ayanamsa(julian_day)

        house_data = []
        houses = list(House)

        for i, cusp_long in enumerate(cusps[1:13]):  # Skip index 0, use 1-12
            # Convert to sidereal
            cusp_sidereal = (cusp_long - ayanamsa) % 360
            sign_num = int(cusp_sidereal / 30)
            degree = cusp_sidereal % 30

            signs = list(ZodiacSign)
            sign = signs[sign_num]
            house = houses[i]

            house_data.append({
                "house_number": i + 1,
                "house_name": house.house_name,
                "house_meaning": house.meaning,
                "cusp_longitude": cusp_sidereal,
                "sign": sign.sign_name,
                "sign_symbol": sign.symbol,
                "degree": degree,
                "formatted": f"House {i+1}: {sign.sign_name} {degree:.2f}°"
            })

        return house_data

    def calculate_planet_position(
        self,
        planet: Planet,
        julian_day: float
    ) -> Dict:
        """Calculate single planet position"""
        try:
            # Calculate position (includes Rahu/Ketu and outer planets)
            result = swe.calc_ut(julian_day, planet.swiss_id, swe.FLG_SWIEPH | swe.FLG_SIDEREAL)

            longitude = result[0][0]  # Longitude in degrees
            latitude = result[0][1]   # Latitude
            distance = result[0][2]   # Distance from Earth
            speed = result[0][3]      # Daily motion

            # Determine sign and degree
            sign_num = int(longitude / 30)
            degree = longitude % 30

            signs = list(ZodiacSign)
            sign = signs[sign_num]

            # Check retrograde (negative speed)
            is_retrograde = speed < 0

            # Calculate nakshatra (27 lunar mansions)
            nakshatra_num = int(longitude / 13.333333)
            nakshatra_pada = int((longitude % 13.333333) / 3.333333) + 1

            # Determine strength/dignity
            dignity = self._calculate_dignity(planet, sign, degree)
            color = self._get_color_code(dignity)

            return {
                "planet": planet.planet_name,
                "symbol": planet.symbol,
                "meaning": planet.meaning,
                "longitude": longitude,
                "latitude": latitude,
                "distance": distance,
                "speed": speed,
                "sign": sign.sign_name,
                "sign_symbol": sign.symbol,
                "sign_num": sign_num,
                "degree": degree,
                "nakshatra": nakshatra_num + 1,
                "nakshatra_pada": nakshatra_pada,
                "retrograde": is_retrograde,
                "dignity": dignity,
                "color": color,
                "formatted": f"{planet.symbol} {planet.planet_name} in {sign.sign_name} {degree:.2f}° {'℞' if is_retrograde else ''}"
            }
        except Exception as e:
            return {
                "planet": planet.planet_name,
                "error": str(e),
                "note": "Position calculation failed"
            }

    def _calculate_dignity(self, planet: Planet, sign: ZodiacSign, degree: float) -> str:
        """Determine planetary dignity/strength"""
        # Check exaltation
        if planet in self.EXALTATIONS:
            exalt_sign, exalt_degree = self.EXALTATIONS[planet]
            if sign == exalt_sign:
                if abs(degree - exalt_degree) < 5:  # Within 5 degrees
                    return "Exalted (Deep)"
                return "Exalted"

        # Check debilitation
        if planet in self.DEBILITATIONS:
            debil_sign, debil_degree = self.DEBILITATIONS[planet]
            if sign == debil_sign:
                if abs(degree - debil_degree) < 5:
                    return "Debilitated (Deep)"
                return "Debilitated"

        # Check own sign
        if planet in self.OWN_SIGNS:
            if sign in self.OWN_SIGNS[planet]:
                return "Own Sign"

        # Default
        return "Neutral"

    def _get_color_code(self, dignity: str) -> str:
        """Get color code based on dignity"""
        color_map = {
            "Exalted (Deep)": "🟡 GOLD",
            "Exalted": "🟢 GREEN",
            "Own Sign": "🔵 CYAN",
            "Neutral": "⚫ BLACK",
            "Debilitated": "🔴 RED",
            "Debilitated (Deep)": "⚪ GRAY"
        }
        return color_map.get(dignity, "⚫ BLACK")

    def determine_house_placement(
        self,
        planet_longitude: float,
        house_cusps: List[Dict]
    ) -> int:
        """Determine which house a planet is in"""
        for i in range(12):
            current_cusp = house_cusps[i]["cusp_longitude"]
            next_cusp = house_cusps[(i + 1) % 12]["cusp_longitude"]

            # Handle sign boundary crossing
            if next_cusp < current_cusp:
                if planet_longitude >= current_cusp or planet_longitude < next_cusp:
                    return i + 1
            else:
                if current_cusp <= planet_longitude < next_cusp:
                    return i + 1

        return 1  # Default to 1st house if calculation fails

    def calculate_complete_chart(
        self,
        birth_datetime: datetime,
        latitude: float,
        longitude: float,
        timezone_name: str = "UTC"
    ) -> Dict:
        """
        Calculate complete birth chart with all 16 planets

        Args:
            birth_datetime: datetime object with birth date and time
            latitude: Birth location latitude
            longitude: Birth location longitude
            timezone_name: Timezone string (e.g., "Asia/Kolkata")

        Returns:
            Complete chart data dictionary
        """
        # Convert to UTC
        tz = pytz.timezone(timezone_name)
        local_dt = tz.localize(birth_datetime)
        utc_dt = local_dt.astimezone(pytz.UTC)

        # Calculate Julian Day
        jd = swe.julday(
            utc_dt.year,
            utc_dt.month,
            utc_dt.day,
            utc_dt.hour + utc_dt.minute / 60.0
        )

        # Calculate Lagna
        ascendant = self.calculate_ascendant(jd, latitude, longitude)

        # Calculate house cusps
        houses = self.calculate_house_cusps(jd, latitude, longitude)

        # Calculate all 16 planetary positions
        planets_data = []
        for planet in Planet:
            planet_pos = self.calculate_planet_position(planet, jd)
            if "error" not in planet_pos:
                # Determine house placement
                house_num = self.determine_house_placement(
                    planet_pos["longitude"],
                    houses
                )
                planet_pos["house"] = house_num
            planets_data.append(planet_pos)

        # Compile complete chart
        chart = {
            "birth_info": {
                "datetime": birth_datetime.isoformat(),
                "timezone": timezone_name,
                "latitude": latitude,
                "longitude": longitude,
                "julian_day": jd
            },
            "lagna": ascendant,
            "houses": houses,
            "planets": planets_data,
            "ayanamsa": swe.get_ayanamsa(jd),
            "chart_type": "16-Planetary Sidereal (Greenstone Lobo Method)"
        }

        return chart

    def __del__(self):
        """Cleanup Swiss Ephemeris"""
        swe.close()


# Example usage
if __name__ == "__main__":
    calculator = ChartCalculator()

    # Example: Calculate chart for birth in Mumbai
    birth_date = datetime(1990, 1, 15, 14, 30)  # Jan 15, 1990, 2:30 PM
    lat, lon = 19.0760, 72.8777  # Mumbai coordinates

    chart = calculator.calculate_complete_chart(
        birth_datetime=birth_date,
        latitude=lat,
        longitude=lon,
        timezone_name="Asia/Kolkata"
    )

    print("\\n=== BIRTH CHART ===")
    print(f"Lagna: {chart['lagna']['formatted']}")
    print(f"\\n16 PLANETARY POSITIONS:")
    for planet in chart['planets']:
        if 'error' not in planet:
            print(f"{planet['formatted']} - House {planet['house']} - {planet['color']}")
