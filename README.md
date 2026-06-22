# CPU Performance Visualizer

A lightweight **Python** tool that samples system CPU usage and generates a clean time-series chart. Designed to be simple, fast, and portfolio-ready.

## ✨ Highlights
- Real-time CPU sampling using `psutil`.
- Exports a publication-ready PNG chart via `matplotlib`.
- Configurable duration and sampling interval.

## 🧰 Tech Stack
- Python 3.9+
- psutil
- matplotlib

## 🚀 Quick Start
```bash
pip install -r requirements.txt
python visualizer.py --duration 30 --interval 0.5 --output cpu_usage.png
```

## 🖼️ Output
A PNG chart is saved to the `--output` path.

## 🗺️ Roadmap
- Add per-core visualization.
- Export CSV and JSON summaries.
- Live updating dashboard mode.
