# Setup Guide

## Prerequisites

- Python 3.11 or higher
- Working microphone
- Internet connection (first run only)

## Installation

### Step 1: Create Virtual Environment

```bash
cd speechy-cli
python3 -m venv venv
```

### Step 2: Activate Virtual Environment

**macOS/Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -e .
```

### Step 4: Verify Installation

```bash
speechy-transcribe --list-devices
```

You should see your available microphones listed.

## First Run

```bash
speechy-transcribe
```

On first run, it will download the Whisper model (~150MB for small model). This happens once.

## Microphone Permissions

### macOS
1. System Preferences → Security & Privacy
2. Click Privacy tab → Microphone
3. Enable for Terminal (or your terminal app)

### Windows
1. Settings → Privacy → Microphone
2. Enable "Allow apps to access your microphone"

### Linux
Usually works by default. If not:
```bash
# Check audio devices
arecord -l

# Test recording
arecord -d 5 test.wav
```

## Testing

```bash
# Quick test
speechy-transcribe --auto

# Speak for a few seconds
# Press Enter
# Check if transcription is accurate
```

## Troubleshooting

### "No audio input devices found"
- Check if microphone is plugged in
- Run: `speechy-transcribe --list-devices`
- Check system sound settings

### "Audio is too quiet"
- Grant microphone permissions
- Check microphone is not muted
- Speak closer to microphone
- Try different microphone

### "Error loading model"
- Check internet connection
- Ensure enough disk space (~500MB)
- Try different model: `--model tiny`

## Uninstallation

```bash
# Deactivate virtual environment
deactivate

# Remove the directory
cd ..
rm -rf speechy-cli
```

## Updating

```bash
cd speechy-cli
source venv/bin/activate
pip install -e . --upgrade
```

