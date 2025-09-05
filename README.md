# Marketing Plan & Timeline Dashboard

A comprehensive Streamlit dashboard for managing marketing initiatives with timeline visualization, weekly task tracking, and strategic framework reference.

## Features

### 📅 Marketing Timeline
- High-level Gantt-chart style overview of all marketing initiatives
- Expandable cards showing campaign details, goals, and timelines
- Visual timeline with color-coded stages and duration tracking

### ✅ My Weekly Tasks
- Interactive date picker to select any week
- Dynamic task checklist based on active campaign stages
- Real-time task identification for selected time periods

### 🎯 Strategic Framework
- Three-pillar marketing philosophy reference
- Demand Generation, Capture, and Lead Nurturing strategies
- Clear guidance on marketing approach and activities

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
streamlit run app.py
```

3. Open your browser to the provided local URL (typically http://localhost:8501)

## Project Structure

- `app.py` - Main Streamlit application entry point
- `marketing_plan_view.py` - Core dashboard function with all UI components
- `requirements.txt` - Python dependencies
- `README.md` - This file

## Usage

The dashboard provides three main views:

1. **Marketing Timeline**: Overview of all campaigns with expandable details
2. **My Weekly Tasks**: Weekly task breakdown with interactive checkboxes
3. **Strategic Framework**: Reference for marketing philosophy and approach

## Customization

To modify marketing initiatives, edit the `initiatives` list in `marketing_plan_view.py`. Each initiative should include:
- `name`: Campaign title with emoji
- `description`: Detailed campaign description
- `goals`: Dictionary with target metrics
- `timeline`: Dictionary with stage names and date ranges

## Deployment

This application can be deployed to:
- Streamlit Cloud
- Heroku
- AWS/GCP/Azure
- Any platform supporting Python web applications

For Streamlit Cloud deployment, simply connect your GitHub repository and the app will deploy automatically.
