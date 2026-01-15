# Sheikh-CLI

Sheikh is an extensible, terminal-first agentic tool designed for developers who live in the command line.

## Features

- **🔌 Extensible:** MCP (Model Context Protocol) support for custom integrations.
- **💻 Terminal-first:** Designed for developers who live in the command line.
- **🛡️ Open source:** Apache 2.0 licensed.

## 📦 Installation

### Pre-requisites before installation

- Python 3.9+
- `pip`
- `git`

### Set the API Key

Before using Sheikh, you need to set your OpenRouter API key as an environment variable. You can get a free key from the [OpenRouter website](https://openrouter.ai/).

```bash
export OPENROUTER_API_KEY="your-api-key"
```

### Installation

To install Sheikh, run the following command in your terminal:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/sheikh-cli/sheikh/main/install.sh)"
```

## Usage

To use Sheikh, simply run the `sheikh` command with a prompt:

```bash
sheikh "What is the capital of Bangladesh?"
```

Sheikh will then respond with the answer to your question.
