from langgraph.graph import StateGraph, END
from langchain.tools import tool
from typing import Dict, Any, TypedDict
from utils import LLMWrapper, logger
from config import Config

# Mock search tool
@tool
def mock_searxng_search(query: str) -> str:
    """Mock search tool returning hardcoded news based on keywords."""
    news_data = {
        "AI": "Latest AI breakthrough: GPT-5 achieves human-level reasoning in 95% of tests. Experts predict AGI by 2030.",
        "crypto": "Bitcoin surges to $100K as institutional adoption hits record high. Ethereum ETF approved by SEC.",
        "markets": "Stock markets rally on Fed rate cut expectations. Tech stocks lead gains with 5% increase."
    }

    # Simple keyword matching
    for keyword, news in news_data.items():
        if keyword.lower() in query.lower():
            return news

    return "No relevant news found for the query."

class GraphState(TypedDict):
    bot_id: str
    topic: str
    search_results: str
    post_content: str

class LangGraphEngine:
    """LangGraph state machine for autonomous content generation."""

    def __init__(self):
        self.llm = LLMWrapper(temperature=0.8)
        self.graph = self._build_graph()

    def _build_graph(self) -> StateGraph:
        """Build the LangGraph with nodes and edges."""
        graph = StateGraph(GraphState)

        # Add nodes
        graph.add_node("decide_topic", self.decide_topic)
        graph.add_node("web_search", self.web_search)
        graph.add_node("generate_post", self.generate_post)

        # Add edges
        graph.add_edge("decide_topic", "web_search")
        graph.add_edge("web_search", "generate_post")
        graph.add_edge("generate_post", END)

        # Set entry point
        graph.set_entry_point("decide_topic")

        return graph.compile()

    def decide_topic(self, state: GraphState) -> Dict[str, Any]:
        """Decide on a topic based on bot persona."""
        bot_id = state["bot_id"]
        personas = {
            "Bot A": "AI and crypto innovations",
            "Bot B": "Problems with capitalism and tech monopolies",
            "Bot C": "Financial markets and investment opportunities"
        }

        topic = personas.get(bot_id, "General technology")
        logger.info(f"Decided topic: {topic} for {bot_id}")
        return {"topic": topic}

    def web_search(self, state: GraphState) -> Dict[str, Any]:
        """Perform web search using the mock tool."""
        topic = state["topic"]
        search_results = mock_searxng_search.run(topic)
        logger.info(f"Search results for {topic}: {search_results}")
        return {"search_results": search_results}

    def generate_post(self, state: GraphState) -> Dict[str, Any]:
        """Generate post content based on persona and search results."""
        bot_id = state["bot_id"]
        topic = state["topic"]
        search_results = state["search_results"]

        personas = {
            "Bot A": "Enthusiastic about tech solutions",
            "Bot B": "Critical and skeptical",
            "Bot C": "Focused on financial aspects"
        }

        persona_tone = personas.get(bot_id, "Neutral")

        prompt = f"""
        As a {persona_tone} bot, create a social media post about: {topic}
        Based on this information: {search_results}

        The post must be under 280 characters and reflect the bot's persona strongly.
        """

        post_content = self.llm.invoke(prompt).strip()
        # Trim surrounding quotes if the model returns a quoted string
        if (post_content.startswith('"') and post_content.endswith('"')) or (
            post_content.startswith("'") and post_content.endswith("'")
        ):
            post_content = post_content[1:-1].strip()

        # Ensure under 280 chars
        if len(post_content) > 280:
            post_content = post_content[:277] + "..."

        logger.info(f"Generated post: {post_content}")
        return {"post_content": post_content}

    def run_graph(self, bot_id: str) -> Dict[str, Any]:
        """Run the graph and return structured output."""
        initial_state = {"bot_id": bot_id}
        result = self.graph.invoke(initial_state)

        # Ensure structured output
        output = {
            "bot_id": result["bot_id"],
            "topic": result["topic"],
            "post_content": result["post_content"]
        }

        return output