/**
 * AstroLife Mobile App
 * Main entry point for React Native application
 * Greenstone Lobo's 16-Planetary Astrology System
 */

import React, { useState } from 'react';
import {
  StyleSheet,
  Text,
  View,
  TextInput,
  TouchableOpacity,
  ScrollView,
  ActivityIndicator,
  SafeAreaView,
} from 'react-native';
import AsyncStorage from '@react-native-async-storage/async-storage';
import axios from 'axios';

// API Configuration
// For physical device on same WiFi, use your computer's IP address
const API_BASE_URL = 'http://10.206.82.224:8000/api';

// Other options:
// - iOS Simulator: 'http://localhost:8000/api'
// - Android Emulator: 'http://10.0.2.2:8000/api'
// - Web Browser: 'http://localhost:8000/api'

interface BirthData {
  date: string;
  time: string;
  location: string;
  latitude?: number;
  longitude?: number;
}

interface ChartData {
  birth_info: any;
  lagna: any;
  planets: any[];
  houses: any[];
}

export default function App() {
  const [birthData, setBirthData] = useState<BirthData>({
    date: '',
    time: '',
    location: '',
  });
  const [chartData, setChartData] = useState<ChartData | null>(null);
  const [analysis, setAnalysis] = useState<string>('');
  const [loading, setLoading] = useState(false);
  const [currentScreen, setCurrentScreen] = useState<'input' | 'chart' | 'analysis'>('input');

  /**
   * Calculate birth chart
   */
  const calculateChart = async () => {
    if (!birthData.date || !birthData.time || !birthData.location) {
      alert('Please fill in all birth details');
      return;
    }

    setLoading(true);
    try {
      const response = await axios.post(`${API_BASE_URL}/calculate-chart`, {
        birth_date: birthData.date,
        birth_time: birthData.time,
        location: birthData.location,
      });

      setChartData(response.data);
      await AsyncStorage.setItem('lastChart', JSON.stringify(response.data));
      setCurrentScreen('chart');
    } catch (error) {
      console.error('Chart calculation error:', error);
      alert('Error calculating chart. Please check your inputs.');
    } finally {
      setLoading(false);
    }
  };

  /**
   * Get AI analysis from MCP server
   */
  const getAnalysis = async (query: string) => {
    if (!chartData) {
      alert('Please calculate chart first');
      return;
    }

    setLoading(true);
    try {
      const response = await axios.post(`${API_BASE_URL}/analyze`, {
        chart_data: chartData,
        query: query || 'Provide complete chart analysis',
      });

      setAnalysis(response.data.analysis);
      setCurrentScreen('analysis');
    } catch (error) {
      console.error('Analysis error:', error);
      alert('Error getting analysis. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  /**
   * Render input screen
   */
  const renderInputScreen = () => (
    <ScrollView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>🌟 AstroLife</Text>
        <Text style={styles.subtitle}>16-Planetary Vedic Astrology</Text>
        <Text style={styles.method}>Greenstone Lobo Method</Text>
      </View>

      <View style={styles.form}>
        <Text style={styles.label}>Birth Date</Text>
        <TextInput
          style={styles.input}
          placeholder="YYYY-MM-DD (e.g., 1990-01-15)"
          value={birthData.date}
          onChangeText={(text) => setBirthData({ ...birthData, date: text })}
        />

        <Text style={styles.label}>Birth Time</Text>
        <TextInput
          style={styles.input}
          placeholder="HH:MM (e.g., 14:30)"
          value={birthData.time}
          onChangeText={(text) => setBirthData({ ...birthData, time: text })}
        />

        <Text style={styles.label}>Birth Location</Text>
        <TextInput
          style={styles.input}
          placeholder="City, Country (e.g., Mumbai, India)"
          value={birthData.location}
          onChangeText={(text) => setBirthData({ ...birthData, location: text })}
        />

        <TouchableOpacity
          style={styles.primaryButton}
          onPress={calculateChart}
          disabled={loading}
        >
          {loading ? (
            <ActivityIndicator color="#fff" />
          ) : (
            <Text style={styles.buttonText}>Calculate Chart</Text>
          )}
        </TouchableOpacity>
      </View>

      <View style={styles.info}>
        <Text style={styles.infoTitle}>16 Planetary System</Text>
        <Text style={styles.infoText}>
          ☀️ Sun, 🌙 Moon, ♂️ Mars, ☿️ Mercury, ♃ Jupiter, ♀️ Venus, ♄ Saturn
        </Text>
        <Text style={styles.infoText}>
          ☊ Rahu, ☋ Ketu (Lunar Nodes)
        </Text>
        <Text style={styles.infoText}>
          ♅ Uranus, ♆ Neptune, ♇ Pluto (Outer Planets)
        </Text>
        <Text style={styles.infoText}>
          ⚸ Planet X, ⚹ Planet Y, ⚺ Planet Z (TNOs)
        </Text>
        <Text style={styles.infoText}>
          ⚷ Chiron (Wounded Healer)
        </Text>
      </View>
    </ScrollView>
  );

  /**
   * Render chart screen
   */
  const renderChartScreen = () => (
    <ScrollView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>📊 Your Birth Chart</Text>
        <TouchableOpacity onPress={() => setCurrentScreen('input')}>
          <Text style={styles.backLink}>← Back</Text>
        </TouchableOpacity>
      </View>

      {chartData && (
        <>
          {/* Lagna */}
          <View style={styles.section}>
            <Text style={styles.sectionTitle}>🔑 Lagna (Ascendant)</Text>
            <Text style={styles.chartText}>{chartData.lagna.formatted}</Text>
          </View>

          {/* Planets */}
          <View style={styles.section}>
            <Text style={styles.sectionTitle}>⭐ 16 Planetary Positions</Text>
            {chartData.planets.map((planet, index) => (
              <View key={index} style={styles.planetRow}>
                <Text style={styles.planetIcon}>{planet.symbol}</Text>
                <Text style={styles.planetName}>{planet.planet}</Text>
                <Text style={styles.planetSign}>{planet.sign}</Text>
                <Text style={styles.planetHouse}>H{planet.house}</Text>
                <Text style={[
                  styles.planetDignity,
                  getColorStyle(planet.color)
                ]}>
                  {planet.dignity}
                </Text>
              </View>
            ))}
          </View>

          {/* Action Buttons */}
          <View style={styles.actionButtons}>
            <TouchableOpacity
              style={styles.primaryButton}
              onPress={() => getAnalysis('Provide complete chart analysis')}
              disabled={loading}
            >
              {loading ? (
                <ActivityIndicator color="#fff" />
              ) : (
                <Text style={styles.buttonText}>Get Complete Analysis</Text>
              )}
            </TouchableOpacity>

            <TouchableOpacity
              style={styles.secondaryButton}
              onPress={() => getAnalysis('Analyze career and profession')}
              disabled={loading}
            >
              <Text style={styles.buttonText}>Career Analysis</Text>
            </TouchableOpacity>

            <TouchableOpacity
              style={styles.secondaryButton}
              onPress={() => getAnalysis('Analyze relationships and marriage')}
              disabled={loading}
            >
              <Text style={styles.buttonText}>Relationship Analysis</Text>
            </TouchableOpacity>

            <TouchableOpacity
              style={styles.secondaryButton}
              onPress={() => getAnalysis('Analyze wealth and finances')}
              disabled={loading}
            >
              <Text style={styles.buttonText}>Wealth Analysis</Text>
            </TouchableOpacity>
          </View>
        </>
      )}
    </ScrollView>
  );

  /**
   * Render analysis screen
   */
  const renderAnalysisScreen = () => (
    <ScrollView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>🔮 AI Analysis</Text>
        <TouchableOpacity onPress={() => setCurrentScreen('chart')}>
          <Text style={styles.backLink}>← Back to Chart</Text>
        </TouchableOpacity>
      </View>

      <View style={styles.section}>
        <Text style={styles.analysisText}>{analysis}</Text>
      </View>

      <TouchableOpacity
        style={styles.primaryButton}
        onPress={() => setCurrentScreen('chart')}
      >
        <Text style={styles.buttonText}>Back to Chart</Text>
      </TouchableOpacity>
    </ScrollView>
  );

  /**
   * Get color style based on planet dignity
   */
  const getColorStyle = (colorCode: string) => {
    if (colorCode.includes('GOLD')) return styles.gold;
    if (colorCode.includes('GREEN')) return styles.green;
    if (colorCode.includes('CYAN')) return styles.cyan;
    if (colorCode.includes('RED')) return styles.red;
    if (colorCode.includes('GRAY')) return styles.gray;
    return styles.black;
  };

  /**
   * Main render
   */
  return (
    <SafeAreaView style={styles.safeArea}>
      {currentScreen === 'input' && renderInputScreen()}
      {currentScreen === 'chart' && renderChartScreen()}
      {currentScreen === 'analysis' && renderAnalysisScreen()}
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  safeArea: {
    flex: 1,
    backgroundColor: '#0a0a1a',
  },
  container: {
    flex: 1,
    backgroundColor: '#0a0a1a',
    padding: 20,
  },
  header: {
    alignItems: 'center',
    marginBottom: 30,
    marginTop: 20,
  },
  title: {
    fontSize: 32,
    fontWeight: 'bold',
    color: '#ffd700',
    marginBottom: 5,
  },
  subtitle: {
    fontSize: 16,
    color: '#fff',
    marginBottom: 3,
  },
  method: {
    fontSize: 12,
    color: '#888',
    fontStyle: 'italic',
  },
  backLink: {
    color: '#4a9eff',
    fontSize: 14,
    marginTop: 10,
  },
  form: {
    marginBottom: 30,
  },
  label: {
    color: '#fff',
    fontSize: 14,
    marginBottom: 8,
    fontWeight: '600',
  },
  input: {
    backgroundColor: '#1a1a2e',
    color: '#fff',
    padding: 15,
    borderRadius: 10,
    marginBottom: 20,
    fontSize: 16,
    borderWidth: 1,
    borderColor: '#2a2a3e',
  },
  primaryButton: {
    backgroundColor: '#4a9eff',
    padding: 15,
    borderRadius: 10,
    alignItems: 'center',
    marginTop: 10,
  },
  secondaryButton: {
    backgroundColor: '#6b46c1',
    padding: 15,
    borderRadius: 10,
    alignItems: 'center',
    marginTop: 10,
  },
  buttonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: '600',
  },
  info: {
    backgroundColor: '#1a1a2e',
    padding: 20,
    borderRadius: 10,
    marginTop: 20,
  },
  infoTitle: {
    color: '#ffd700',
    fontSize: 18,
    fontWeight: 'bold',
    marginBottom: 10,
  },
  infoText: {
    color: '#ccc',
    fontSize: 13,
    marginBottom: 5,
  },
  section: {
    backgroundColor: '#1a1a2e',
    padding: 20,
    borderRadius: 10,
    marginBottom: 20,
  },
  sectionTitle: {
    color: '#ffd700',
    fontSize: 20,
    fontWeight: 'bold',
    marginBottom: 15,
  },
  chartText: {
    color: '#fff',
    fontSize: 16,
  },
  planetRow: {
    flexDirection: 'row',
    alignItems: 'center',
    paddingVertical: 8,
    borderBottomWidth: 1,
    borderBottomColor: '#2a2a3e',
  },
  planetIcon: {
    fontSize: 20,
    width: 30,
  },
  planetName: {
    color: '#fff',
    fontSize: 14,
    flex: 2,
    fontWeight: '600',
  },
  planetSign: {
    color: '#ccc',
    fontSize: 12,
    flex: 2,
  },
  planetHouse: {
    color: '#888',
    fontSize: 12,
    flex: 1,
  },
  planetDignity: {
    fontSize: 11,
    flex: 2,
    fontWeight: '500',
  },
  actionButtons: {
    marginBottom: 30,
  },
  analysisText: {
    color: '#fff',
    fontSize: 14,
    lineHeight: 22,
  },
  // Color styles
  gold: { color: '#ffd700' },
  green: { color: '#4ade80' },
  cyan: { color: '#22d3ee' },
  black: { color: '#888' },
  red: { color: '#ef4444' },
  gray: { color: '#6b7280' },
});
