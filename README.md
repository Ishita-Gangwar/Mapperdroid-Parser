# Zero-Dependency Stateful Web Parser

A lightweight Python framework designed to bypass heavy browser automation layers (like Selenium/Puppeteer) by combining direct network API interception with a custom state-machine HTML parser.

Inspired by the structural analysis methodologies used in **MapperDroid**.

## 🏗️ Architecture

* **`engine.py`**: Resilient HTTP network client with native exponential backoff for handling rate limits (HTTP 429) and network drops.
* **`parsers.py`**: A clean, stateful `HTMLParser` that implements a tag-tracking array stack to accurately extract target layout structures ("boxes") without element bleeding.
* **`storage.py`**: Disk serialization module that records unstructured data drops into clean JSON arrays.
* **`main.py`**: Core pipeline orchestrating the data interception and parsing workflow.

## 🚀 Quick Start

1. **Clone the project:**
   ```bash
   git clone [https://github.com/rks101/your-repo.git](https://github.com/rks101/your-repo.git)
   cd your-repo