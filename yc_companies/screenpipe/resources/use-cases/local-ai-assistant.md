# Local AI assistant | private AI that knows your desktop

**URL:** https://screenpipe.com/resources/use-cases/local-ai-assistant
**Description:** Private AI assistant that runs locally and knows everything on your screen. screenpipe provides desktop context to local LLMs like Ollama. No data leaves your computer.

---

## Your private AI that knows everything

AI assistant that sees your screen, understands your work, and can run locally with Ollama or another local LLM.

Get started
Watch demo
Discord

### See it in action

### Cloud AI has problems

ChatGPT and Claude are powerful, but come with tradeoffs.

### Local AI with desktop context

screenpipe captures your screen and feeds context to a local LLM running on your machine. Ask questions, search history, get help - all without internet.

#### Privacy controls

#### Works offline

#### Desktop aware

#### Your choice of model

### How it works

1
Install Ollama

Download Ollama and pull a model. Llama 3.2 or Mistral work well for most tasks.

# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull a model (choose one)
ollama pull llama3.2        # 3B params, fast
ollama pull mistral         # 7B params, balanced
ollama pull qwen2.5:7b      # 7B params, strong general use

# Verify it's running
ollama list
2
Install and configure screenpipe

Download screenpipe and point it to your Ollama instance in Settings.

# Download screenpipe from screenpi.pe
# Or install via CLI:
curl -fsSL https://screenpi.pe/install.sh | sh

# Start screenpipe
screenpipe

# In Settings → AI Provider:
# - Select "Ollama"
# - Model: llama3.2 (or your chosen model)
# - URL: http://localhost:11434
3
Ask anything

Use the screenpipe chat or integrate with your own app. The LLM has access to your screen context.

# Example: Query screenpipe API with context
curl -X POST "http://localhost:3030/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What error did I see in the terminal?",
    "use_context": true
  }'

#### Install Ollama

Download Ollama and pull a model. Llama 3.2 or Mistral work well for most tasks.

# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull a model (choose one)
ollama pull llama3.2        # 3B params, fast
ollama pull mistral         # 7B params, balanced
ollama pull qwen2.5:7b      # 7B params, strong general use

# Verify it's running
ollama list

#### Install and configure screenpipe

Download screenpipe and point it to your Ollama instance in Settings.

# Download screenpipe from screenpi.pe
# Or install via CLI:
curl -fsSL https://screenpi.pe/install.sh | sh

# Start screenpipe
screenpipe

# In Settings → AI Provider:
# - Select "Ollama"
# - Model: llama3.2 (or your chosen model)
# - URL: http://localhost:11434

#### Ask anything

Use the screenpipe chat or integrate with your own app. The LLM has access to your screen context.

# Example: Query screenpipe API with context
curl -X POST "http://localhost:3030/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What error did I see in the terminal?",
    "use_context": true
  }'

### Code examples

Ollama models for different use cases

Choose based on your hardware and needs

# Fast responses (4GB RAM)
ollama pull llama3.2          # 3B, general purpose
ollama pull phi3:mini         # 3.8B, Microsoft's efficient model

# Balanced (8GB RAM)
ollama pull mistral           # 7B, great for coding
ollama pull qwen2.5:7b        # 7B, strong general use

# Maximum quality (16GB+ RAM)
ollama pull llama3.1:70b      # 70B, best quality
ollama pull mixtral           # MoE model, strong quality

# Coding focused
ollama pull codellama         # Optimized for code
ollama pull qwen2.5-coder     # Strong at programming
Verify your setup

Check that everything is working

# Check Ollama is running
curl http://localhost:11434/api/tags

# Check screenpipe is running
curl http://localhost:3030/health

# Test a simple query
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2",
  "prompt": "Hello, how are you?",
  "stream": false
}'

#### Ollama models for different use cases

Choose based on your hardware and needs

#### Verify your setup

Check that everything is working

### Key benefits

Local-only mode available for sensitive workflows
No API costs or subscriptions
Works without internet connection
Full control over the AI model
Corporate and compliance friendly

### Frequently asked questions

What computer specs do I need to run local AI?

For smaller models (3-7B parameters), 8GB RAM is sufficient. For larger models (13B+), 16GB or more is recommended. Apple Silicon Macs and NVIDIA GPUs significantly improve performance, but CPU-only works too.

Which local LLM should I use with screenpipe?

Llama 3.2 (3B) is great for fast responses on modest hardware. Mistral (7B) offers a good balance. Larger Llama or Mixtral models are better for heavier reasoning. For coding, try CodeLlama or Qwen Coder.

How does local AI compare to ChatGPT or Claude?

Modern local models are surprisingly capable for most tasks. They won't match Claude Opus on complex reasoning, but they handle everyday questions, coding help, and search tasks well. The privacy and cost benefits often outweigh the capability gap.

Can I switch between local and cloud AI?

Yes. screenpipe supports multiple AI backends. Use local AI for sensitive work and cloud AI when you need maximum capability. You can switch in settings anytime.

### Related use cases

Open source Rewind alternative

Everything Rewind does - 24/7 screen recording, AI search, instant recall - but open source and private. Your data stays on your device.

Learn more
screenpipe for developers

Open source API for AI agents that can see your screen. Access screen recordings, screen text, and audio transcriptions through simple HTTP endpoints on localhost:3030.

Learn more
screenpipe + Claude

Connect screenpipe to Claude Desktop via MCP. Claude can search your screen history, find what you were working on, and understand your full context.

Learn more

#### Open source Rewind alternative

Everything Rewind does - 24/7 screen recording, AI search, instant recall - but open source and private. Your data stays on your device.

#### screenpipe for developers

Open source API for AI agents that can see your screen. Access screen recordings, screen text, and audio transcriptions through simple HTTP endpoints on localhost:3030.

#### screenpipe + Claude

Connect screenpipe to Claude Desktop via MCP. Claude can search your screen history, find what you were working on, and understand your full context.

### Get your private AI assistant

AI power without privacy compromise.

Download screenpipe
Star on GitHub
