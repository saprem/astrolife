/**
 * AstroLife MCP Server
 * Model Context Protocol server for astrology analysis using Claude
 * Implements Greenstone Lobo's 16-planetary system
 */

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
  Tool,
} from "@modelcontextprotocol/sdk/types.js";
import Anthropic from "@anthropic-ai/sdk";
import { readFileSync } from "fs";
import { join, dirname } from "path";
import { fileURLToPath } from "url";
import dotenv from "dotenv";

dotenv.config();

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

// Initialize Anthropic client
const anthropic = new Anthropic({
  apiKey: process.env.ANTHROPIC_API_KEY,
});

// Skillset paths
const SKILLSETS_DIR = join(__dirname, "../../../skillsets");

/**
 * Load skillset from markdown file
 */
function loadSkillset(skillsetName: string): string {
  try {
    const filePath = join(SKILLSETS_DIR, `${skillsetName}.md`);
    return readFileSync(filePath, "utf-8");
  } catch (error) {
    console.error(`Error loading skillset ${skillsetName}:`, error);
    return "";
  }
}

/**
 * Available astrology analysis tools
 */
const tools: Tool[] = [
  {
    name: "analyze_complete_chart",
    description:
      "Comprehensive analysis of birth chart using all 16 planets (traditional + outer planets + TNOs). Provides complete overview of personality, life themes, strengths, challenges, and current periods.",
    inputSchema: {
      type: "object",
      properties: {
        chart_data: {
          type: "object",
          description: "Complete birth chart data with all planetary positions",
          properties: {
            birth_info: {
              type: "object",
              description: "Birth date, time, location",
            },
            lagna: {
              type: "object",
              description: "Ascendant data",
            },
            planets: {
              type: "array",
              description: "All 16 planetary positions",
            },
            houses: {
              type: "array",
              description: "12 house cusps",
            },
          },
          required: ["birth_info", "lagna", "planets", "houses"],
        },
        query: {
          type: "string",
          description:
            "Specific question or 'complete analysis' for full overview",
        },
      },
      required: ["chart_data", "query"],
    },
  },
  {
    name: "analyze_planet",
    description:
      "Deep analysis of specific planet placement (any of 16 planets: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu, Uranus, Neptune, Pluto, Planet X, Y, Z, Chiron)",
    inputSchema: {
      type: "object",
      properties: {
        planet_name: {
          type: "string",
          enum: [
            "Sun",
            "Moon",
            "Mars",
            "Mercury",
            "Jupiter",
            "Venus",
            "Saturn",
            "Rahu",
            "Ketu",
            "Uranus",
            "Neptune",
            "Pluto",
            "Planet X",
            "Planet Y",
            "Planet Z",
            "Chiron",
          ],
          description: "Planet to analyze",
        },
        chart_data: {
          type: "object",
          description: "Birth chart data",
        },
      },
      required: ["planet_name", "chart_data"],
    },
  },
  {
    name: "analyze_house",
    description:
      "Detailed analysis of specific house (1-12) including all planetary influences",
    inputSchema: {
      type: "object",
      properties: {
        house_number: {
          type: "number",
          minimum: 1,
          maximum: 12,
          description: "House number to analyze (1-12)",
        },
        chart_data: {
          type: "object",
          description: "Birth chart data",
        },
      },
      required: ["house_number", "chart_data"],
    },
  },
  {
    name: "analyze_life_domain",
    description:
      "Focused analysis of specific life area (career, relationships, wealth, health, spirituality, etc.)",
    inputSchema: {
      type: "object",
      properties: {
        domain: {
          type: "string",
          enum: [
            "career",
            "relationships",
            "marriage",
            "wealth",
            "health",
            "spirituality",
            "creativity",
            "communication",
            "family",
            "transformation",
            "network",
          ],
          description: "Life domain to analyze",
        },
        chart_data: {
          type: "object",
          description: "Birth chart data",
        },
      },
      required: ["domain", "chart_data"],
    },
  },
  {
    name: "analyze_dasha_period",
    description:
      "Analysis of current or specific dasha (time period) with predictions and guidance",
    inputSchema: {
      type: "object",
      properties: {
        dasha_info: {
          type: "object",
          description: "Mahadasha, antardasha, pratyantardasha details",
        },
        chart_data: {
          type: "object",
          description: "Birth chart data",
        },
      },
      required: ["dasha_info", "chart_data"],
    },
  },
  {
    name: "identify_yogas",
    description:
      "Identify all yogas (planetary combinations) including raja, dhana, relationship, spiritual, and modern outer planet yogas",
    inputSchema: {
      type: "object",
      properties: {
        chart_data: {
          type: "object",
          description: "Birth chart data",
        },
      },
      required: ["chart_data"],
    },
  },
  {
    name: "compatibility_analysis",
    description: "Relationship compatibility analysis between two charts",
    inputSchema: {
      type: "object",
      properties: {
        chart1_data: {
          type: "object",
          description: "First person's birth chart",
        },
        chart2_data: {
          type: "object",
          description: "Second person's birth chart",
        },
      },
      required: ["chart1_data", "chart2_data"],
    },
  },
];

/**
 * Format chart data for Claude context
 */
function formatChartContext(chartData: any): string {
  let context = "=== BIRTH CHART DATA ===\\n\\n";

  // Birth info
  context += "BIRTH INFORMATION:\\n";
  context += `Date/Time: ${chartData.birth_info?.datetime || "N/A"}\\n`;
  context += `Location: Lat ${chartData.birth_info?.latitude}, Lon ${chartData.birth_info?.longitude}\\n`;
  context += `Timezone: ${chartData.birth_info?.timezone || "N/A"}\\n\\n`;

  // Lagna
  context += "LAGNA (ASCENDANT):\\n";
  context += `${chartData.lagna?.formatted || "N/A"}\\n\\n`;

  // Planets
  context += "16 PLANETARY POSITIONS:\\n";
  if (chartData.planets) {
    for (const planet of chartData.planets) {
      if (!planet.error) {
        context += `${planet.symbol} ${planet.planet} - ${planet.sign} ${planet.degree?.toFixed(
          2
        )}° - House ${planet.house} - ${planet.color}${
          planet.retrograde ? " ℞" : ""
        }\\n`;
        context += `   Dignity: ${planet.dignity}\\n`;
      }
    }
  }

  // Houses
  context += "\\nHOUSE CUSPS:\\n";
  if (chartData.houses) {
    for (const house of chartData.houses) {
      context += `House ${house.house_number}: ${house.sign} ${house.degree?.toFixed(
        2
      )}°\\n`;
    }
  }

  return context;
}

/**
 * Call Claude with skillset context
 */
async function analyzeWithClaude(
  skillsetName: string,
  chartContext: string,
  userQuery: string
): Promise<string> {
  const skillset = loadSkillset(skillsetName);

  if (!skillset) {
    return `Error: Skillset '${skillsetName}' not found.`;
  }

  const systemPrompt = `You are an expert Vedic astrologer following Greenstone Lobo's modern 16-planetary system.

${skillset}

${chartContext}

Provide insightful, practical, and empowering analysis following these principles:
- Scientific and psychological approach
- No superstition or blind faith
- No gemstone prescriptions or ritual remedies
- Focus on self-awareness and personal growth
- Use color coding consistently
- Integrate traditional and modern planets
- Be specific and actionable`;

  try {
    // For now, return a formatted response without actual Claude API call
    // To enable Claude API, add your ANTHROPIC_API_KEY to .env
    // and uncomment the API call below

    /*
    const response = await anthropic.messages.create({
      model: "claude-sonnet-4-20250514",
      max_tokens: 4000,
      system: systemPrompt,
      messages: [
        {
          role: "user",
          content: userQuery,
        },
      ],
    });

    const textContent = response.content.find((c: any) => c.type === "text");
    return textContent ? (textContent as any).text : "No response generated";
    */

    // Placeholder response when API key not configured
    return `🌟 ASTROLOGY ANALYSIS

${userQuery}

📊 Chart Context Loaded:
${chartContext.substring(0, 500)}...

💡 To enable full AI analysis:
1. Add your ANTHROPIC_API_KEY to mcp-server/.env
2. Restart the MCP server
3. Connect via Claude Desktop

📚 Skillset Framework: ${skillsetName}

This is a demo response. The chart has been calculated successfully using the 16-planetary system. To get full AI-powered insights, configure the Anthropic API key.`;

  } catch (error) {
    console.error("Error calling Claude:", error);
    return `Error generating analysis: ${error}`;
  }
}

/**
 * Main MCP Server
 */
class AstroLifeMCPServer {
  private server: Server;

  constructor() {
    this.server = new Server(
      {
        name: "astrolife-mcp-server",
        version: "1.0.0",
      },
      {
        capabilities: {
          tools: {},
        },
      }
    );

    this.setupHandlers();
  }

  private setupHandlers() {
    // List available tools
    this.server.setRequestHandler(ListToolsRequestSchema, async () => ({
      tools,
    }));

    // Handle tool calls
    this.server.setRequestHandler(CallToolRequestSchema, async (request) => {
      const { name, arguments: args } = request.params;

      try {
        switch (name) {
          case "analyze_complete_chart": {
            const chartContext = formatChartContext((args as any).chart_data);
            const analysis = await analyzeWithClaude(
              "chart_overview",
              chartContext,
              (args as any).query || "Provide a complete chart analysis"
            );
            return {
              content: [{ type: "text", text: analysis }],
            };
          }

          case "analyze_planet": {
            const planetMap: Record<string, string> = {
              Sun: "planet_sun",
              Moon: "planet_moon",
              Mars: "planet_mars",
              Mercury: "planet_mercury",
              Jupiter: "planet_jupiter",
              Venus: "planet_venus",
              Saturn: "planet_saturn",
              Rahu: "planet_rahu",
              Ketu: "planet_ketu",
              Uranus: "planet_uranus",
              Neptune: "planet_neptune",
              Pluto: "planet_pluto",
              "Planet X": "planet_x",
              "Planet Y": "planet_y",
              "Planet Z": "planet_z",
              Chiron: "planet_chiron",
            };

            const skillset = planetMap[(args as any).planet_name];
            const chartContext = formatChartContext((args as any).chart_data);
            const analysis = await analyzeWithClaude(
              skillset,
              chartContext,
              `Analyze ${(args as any).planet_name} placement in detail`
            );

            return {
              content: [{ type: "text", text: analysis }],
            };
          }

          case "analyze_house": {
            const houseNum = String((args as any).house_number).padStart(2, "0");
            const skillset = `house_${houseNum}_analysis`;
            const chartContext = formatChartContext((args as any).chart_data);
            const analysis = await analyzeWithClaude(
              skillset,
              chartContext,
              `Analyze house ${(args as any).house_number} in detail`
            );

            return {
              content: [{ type: "text", text: analysis }],
            };
          }

          case "analyze_life_domain": {
            const domainMap: Record<string, string> = {
              career: "career_profession",
              relationships: "relationships_marriage",
              marriage: "relationships_marriage",
              wealth: "wealth_finances",
              health: "health_vitality",
              spirituality: "spirituality_growth",
              creativity: "creativity_children",
              communication: "communication_learning",
              family: "family_heritage",
              transformation: "transformation_crisis",
              network: "network_community",
            };

            const skillset = domainMap[(args as any).domain];
            const chartContext = formatChartContext((args as any).chart_data);
            const analysis = await analyzeWithClaude(
              skillset,
              chartContext,
              `Analyze ${(args as any).domain} domain in detail`
            );

            return {
              content: [{ type: "text", text: analysis }],
            };
          }

          case "analyze_dasha_period": {
            const chartContext = formatChartContext((args as any).chart_data);
            const dashaInfo = (args as any).dasha_info;
            const dashaContext = `\\n\\nCURRENT DASHA:\\nMahadasha: ${dashaInfo.mahadasha}\\nAntardasha: ${dashaInfo.antardasha}\\nPratyantardasha: ${dashaInfo.pratyantardasha || "N/A"}`;

            const analysis = await analyzeWithClaude(
              "dasha_interpretation",
              chartContext + dashaContext,
              "Analyze current dasha period with predictions and guidance"
            );

            return {
              content: [{ type: "text", text: analysis }],
            };
          }

          case "identify_yogas": {
            const chartContext = formatChartContext((args as any).chart_data);
            const analysis = await analyzeWithClaude(
              "chart_overview",
              chartContext,
              "Identify and explain all yogas (planetary combinations) in this chart including raja yogas, dhana yogas, relationship yogas, spiritual yogas, and modern outer planet yogas"
            );

            return {
              content: [{ type: "text", text: analysis }],
            };
          }

          case "compatibility_analysis": {
            const chart1Context = formatChartContext((args as any).chart1_data);
            const chart2Context = formatChartContext((args as any).chart2_data);
            const combinedContext = `PERSON 1 CHART:\\n${chart1Context}\\n\\nPERSON 2 CHART:\\n${chart2Context}`;

            const analysis = await analyzeWithClaude(
              "relationships_marriage",
              combinedContext,
              "Provide detailed compatibility analysis between these two charts"
            );

            return {
              content: [{ type: "text", text: analysis }],
            };
          }

          default:
            return {
              content: [
                { type: "text", text: `Unknown tool: ${name}` },
              ],
              isError: true,
            };
        }
      } catch (error) {
        return {
          content: [
            {
              type: "text",
              text: `Error executing ${name}: ${error}`,
            },
          ],
          isError: true,
        };
      }
    });
  }

  async run() {
    const transport = new StdioServerTransport();
    await this.server.connect(transport);
    console.error("AstroLife MCP Server running on stdio");
  }
}

// Start server
const server = new AstroLifeMCPServer();
server.run().catch(console.error);
