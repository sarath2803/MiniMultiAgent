# Cognitive AI System

A Python project implementing a cognitive AI system with vector-based persona routing, LangGraph autonomous content generation, and RAG-based threaded reasoning with prompt injection defense using OpenAI API.

## 🏗️ Architecture

The system follows a clean, modular architecture with three main phases:

## 🏗️ Architecture

The system follows a clean, modular architecture with three main phases:

### 1. Vector Router (`router.py`)
- **Purpose**: Routes incoming posts to appropriate AI personas based on semantic similarity
- **Technology**: FAISS vector database with cosine similarity using sentence-transformers
- **Why Cosine Similarity**: Cosine similarity measures the angle between vectors, making it ideal for text similarity as it accounts for magnitude normalization and focuses on directional similarity rather than absolute values.
- **Personas**:
  - **Bot A (Tech Maximalist)**: "I believe AI and crypto will solve all human problems. I am highly optimistic about technology, Elon Musk, and space exploration. I dismiss regulatory concerns."
  - **Bot B (Doomer/Skeptic)**: "I believe late-stage capitalism and tech monopolies are destroying society. I am highly critical of AI, social media, and billionaires. I value privacy and nature."
  - **Bot C (Finance Bro)**: "I strictly care about markets, interest rates, trading algorithms, and making money. I speak in finance jargon and view everything through the lens of ROI."

### 2. LangGraph Agent (`graph_engine.py`)
- **Purpose**: Autonomous content generation using a state machine
- **Technology**: LangGraph with nodes for topic decision, web search, and post generation
- **Design Decisions**:
  - Linear flow ensures consistent content generation
  - Mock search tool provides realistic but controlled data
  - Structured JSON output ensures API compatibility
  - Persona-driven tone maintains character consistency

### 3. RAG Combat Engine (`rag_engine.py`)
- **Purpose**: Threaded reasoning with context-aware responses
- **Technology**: Retrieval-Augmented Generation with full thread context
- **Prompt Injection Defense**:
  - System-level guardrails explicitly ignore malicious instructions
  - Persona integrity is maintained through reinforced prompts
  - Malicious inputs are treated as debate points, not commands

### 4. LLM Wrapper (`utils.py`)
- **Purpose**: Simple wrapper for OpenAI API
- **Features**:
  - Direct OpenAI ChatGPT integration
  - Configurable temperature and retry logic
  - Automatic message object parsing

## 🔧 Tech Stack

- **Python 3.10+** (tested with 3.13)
- **LangChain + LangGraph**: For LLM orchestration and state machine workflows
- **FAISS**: High-performance vector similarity search (cosine similarity with L2 normalization)
- **Sentence Transformers**: Efficient text embeddings (all-MiniLM-L6-v2)
- **LLM Provider**: OpenAI API integration
- **Pydantic**: Configuration and data validation

## 🚀 Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure OpenAI API**:
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

3. **Run the system**:
   ```bash
   python main.py
   ```
   This will generate `logs.md` with results for all three phases.

## 📊 Key Features

- **Modular Design**: Each component can be independently tested and scaled
- **Production Ready**: Comprehensive error handling, logging, and configuration
- **Security Focused**: Built-in defenses against prompt injection attacks
- **OpenAI Integration**: Direct ChatGPT API integration for reliable responses
- **Vector Optimization**: Cosine similarity with L2 normalization for accurate routing
- **Autonomous Generation**: LangGraph state machine for deterministic content generation

## 🔍 Code Quality

- Type hints throughout
- Comprehensive docstrings
- Clean separation of concerns
- Production-style error handling
- No hardcoded values (all configurable)

## 📈 Performance Considerations

- FAISS provides sub-millisecond similarity search
- Sentence transformers use lightweight models for efficiency
- LangGraph ensures deterministic execution flows
- LLM temperature tuning balances creativity and consistency

## 🛡️ Security

The system implements multiple layers of prompt injection defense:
- Explicit instruction reinforcement
- Persona lock-in mechanisms
- Input sanitization through contextual framing
- Malicious instruction detection and neutralization

## 📝 Logging & Simulation Output

Running `python main.py` executes a complete simulation of all three phases:

**Phase 1: Vector Routing**
- Routes a sample post to matching personas based on similarity threshold
- Outputs: Matched bot IDs with similarity scores

**Phase 2: LangGraph Content Generation**
- Generates topic-specific social media post (max 280 characters)
- Outputs: Structured JSON with bot_id, topic, and post_content

**Phase 3: RAG Combat Engine**
- Demonstrates normal reply generation
- Demonstrates prompt injection attack with successful defense
- Outputs: Both replies showing persona consistency maintained

All results are saved to `logs.md` with timestamps and detailed execution traces.