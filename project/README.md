# Accessibility Helper for the Visually Impaired

An AI agent that explains Kaggle notebooks, charts, and code in a clear, screen-reader-friendly way.

Built with love for the "Agents for Good" competition.

## Features
- Converts complex visualizations into simple spoken descriptions
- Explains code step-by-step in plain language
- Respects user preferences (short/long explanations, reading speed)
- Fully accessible output (perfect for screen readers)

## Quick Start
```python
from project.main_agent import run_agent

print(run_agent("https://www.kaggle.com/code/alexisbcook/hello-seaborn"))
