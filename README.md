# Streamlit Component Showcase 🚀

A comprehensive demonstration of the major components available in the [Streamlit](https://streamlit.io/) framework. This application serves as a reference and interactive playground for exploring Streamlit's capabilities in text rendering, data visualization, interactive widgets, and more.

## 🌟 Features

Explore the various capabilities of Streamlit through categorized tabs:
- **📝 Text:** Titles, headers, subheaders, Markdown, code blocks, and LaTeX.
- **📊 Data:** Interactive dataframes, static tables, metrics, and JSON visualization.
- **🔘 Widgets:** Buttons, checkboxes, radio buttons, select boxes, sliders, and more.
- **📈 Charts:** Line charts, area charts, bar charts, and interactive maps.
- **🖼️ Media:** Image display and file uploading.
- **🏗️ Layout:** Expanders, columns, and containers.
- **🚦 Status:** Progress bars, spinners, and status messages (success, info, warning, error).

## 🛠️ Installation

This project uses [uv](https://github.com/astral-sh/uv) for fast, reliable dependency management.

### Prerequisites
- **Python:** 3.10 or higher
- **uv:** [Installation guide](https://github.com/astral-sh/uv#installation)

### Setup
1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/streamlit-demo.git
   cd streamlit-demo
   ```

2. **Install dependencies:**
   ```bash
   uv sync
   ```
   This command will automatically create a virtual environment and install all required packages listed in `pyproject.toml`.

## 🚀 Running the App

To launch the Streamlit application:

```bash
uv run streamlit run main.py
```

Once running, the app will be accessible at `http://localhost:8501` in your web browser.

## 📂 Project Structure

- `main.py`: The primary entry point containing the Streamlit application logic.
- `pyproject.toml`: Project metadata and dependency definitions.

---
*Created as a demonstration of Streamlit's versatile UI components.*
