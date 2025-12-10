# Leaf Disease Detection

A web application for detecting diseases in leaf images using Roboflow's inference API.

Project: https://universe.roboflow.com/projects-h0apg/disease-detection-0slun/browse

## Setup

1. Create a `.env` file with your Roboflow credentials:
```
ROBOFLOW_URL=https://serverless.roboflow.com
ROBOFLOW_API_KEY=your_api_key_here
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

## Usage

1. Click the upload area or drag and drop an image of a leaf
2. Click "Detect Disease" button
3. View the original and annotated images side by side

The annotated images are saved in the `output/` directory.
