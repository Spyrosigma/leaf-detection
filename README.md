# Leaf Disease Detection

A web application for detecting diseases in leaf images using Roboflow's inference API.

Project: https://universe.roboflow.com/projects-h0apg/disease-detection-0slun/browse

## Setup

1. Create a `.env` file with your API credentials:
```
ROBOFLOW_URL=https://serverless.roboflow.com
ROBOFLOW_API_KEY=your_roboflow_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

2. Install dependencies:
```bash
uv sync
```

3. Activate the virtual environment:
```bash
source .venv/bin/activate
```

## Running the Application

Start the FastAPI server:
```bash
python app.py
```

Then open your browser and navigate to:
```
http://localhost:8000
```

## Features

- 🔍 **Disease Detection**: Uses Roboflow's computer vision model to detect leaf diseases
- 🩺 **AI-Powered Remedies**: Leverages Groq's LLaMA vision model to provide treatment recommendations
- 🖼️ **Visual Comparison**: Side-by-side view of original and annotated images
- 💾 **Automatic Saving**: All annotated images saved to `output/` directory

## Usage

1. Click the upload area or drag and drop an image of a leaf
2. Click "Detect Disease" button
3. View the detection results:
   - Original image on the left
   - Annotated image with bounding boxes on the right
   - AI-generated remedy recommendations below
