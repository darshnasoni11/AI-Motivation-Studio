# AI Motivation Studio

A premium, dark-glassmorphism Streamlit frontend for an AI-powered motivational
quote product — founder-dashboard styling, black/purple gradients, animated
quote cards, favorites, image export, and a live usage metrics dashboard.

## Project Structure

```
ai_motivation_studio/
├── app.py                     # Main Streamlit app
├── requirements.txt
├── README.md
├── assets/
│   └── style.css              # Glassmorphism theme (colors, cards, buttons, animations)
├── data/
│   └── quotes.py               # Curated quote bank + offline remix engine
└── utils/
    ├── quote_generator.py      # Generation layer (live AI if key present, else offline)
    └── image_generator.py      # Renders quote cards as downloadable PNG images
```

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app works fully offline out of the box. To enable live AI-generated quotes
via the Anthropic API instead of the offline template engine, set:

```bash
export ANTHROPIC_API_KEY="your-key-here"
```

## Features

- Hero section with gradient title and badge
- Animated glass quote card (fade/slide-in on generate)
- Category selection: AI Engineer, Entrepreneur, Founder, Student, Fitness, Leadership
- Generate, Copy (clipboard), Save Favorite, Download as Image, and
  LinkedIn-formatted share text
- Sidebar with category picker, live usage metrics, and saved favorites
- Plotly horizontal bar chart showing quotes generated per category
- Fully responsive layout for mobile and desktop
