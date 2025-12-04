# wp-make-screenshot-cli

A Python script for automated screenshot image processing. Crops, resizes, and optimizes screenshot images for web use.

## Features

- **Step 1**: Crop image to 1400px width from center-top, maintaining full height
- **Step 2**: Resize image to 1200px width while preserving aspect ratio
- **Step 3**: Final crop to 1200px width × 900px height from center-top

## Requirements

- Python 3.6+
- Pillow (PIL)

## Setup

### 1. Create Virtual Environment

```bash
python3 -m venv .venv
```

### 2. Activate Virtual Environment

**Linux/macOS:**
```bash
source .venv/bin/activate
```

**Windows:**
```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

1. Place your `screenshot.png` in the project root directory
2. Run the script:

```bash
python main.py
```

3. Processed image will be saved to `resize/screenshot.png`

## Project Structure

```
wp-make-screenshot-cli/
├── main.py               # Main processing script
├── requirements.txt      # Python dependencies
├── .venv/                # Virtual environment (auto-generated)
├── resize/               # Resized output directory (auto-generated)
└── README.md            # This file
```

## Notes

- The original `screenshot.png` is not modified
- The `resize` directory is created automatically if it doesn't exist
- All operations preserve image quality using Pillow's default settings
