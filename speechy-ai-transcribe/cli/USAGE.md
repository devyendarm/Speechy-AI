# Speechy Transcribe - Usage Guide

## Quick Start

```bash
cd /Users/devyendarmaganti/Documents/Projects/DashboardReactApp/speechy-cli
source venv/bin/activate
speechy-transcribe
```

## How It Works

1. **Select microphone** - Choose from available microphones (or press Enter for default)
2. **🎤 Recording starts** - Speak now!
3. **⏎ Press ENTER** - When you're done speaking
4. **📝 Get transcript** - Instant, accurate transcription
5. **💾 Auto-saved** - Both transcript.txt and audio.wav are saved

## Microphone Selection

### Interactive Selection (Default)
When you run without `--device` flag, you'll see:

```
Available microphones:
  1. BlackHole 2ch
  2. MacBook Pro Microphone (default)
  3. Microsoft Teams Audio

Select microphone (enter number, or press Enter for default):
```

- **Enter a number** (1, 2, 3) to select specific microphone
- **Press Enter** to use default (MacBook Pro Microphone)

### Auto-Select Microphone
Skip the prompt:
```bash
speechy-transcribe --auto
```

### Specify Device Directly
```bash
speechy-transcribe --device 2
```

### List Available Devices
```bash
speechy-transcribe --list-devices
```

## Changing System Default Microphone

**macOS:**
1. Open **System Preferences**
2. Click **Sound** → **Input** tab
3. Select your preferred microphone
4. The selected device becomes the system default

**Note:** Speechy Transcribe auto-selects MacBook Pro Microphone if found, regardless of system default.

## Model Selection for Better Accuracy

```bash
# Default - Small model (good balance)
speechy-transcribe

# Faster but less accurate
speechy-transcribe --model tiny

# Better accuracy (recommended for important transcriptions)
speechy-transcribe --model medium

# Best accuracy (slower)
speechy-transcribe --model large-v3
```

**Accuracy comparison:**
- `tiny`: ~85% accuracy, fastest
- `base`: ~90% accuracy, fast
- `small`: ~93% accuracy, good balance ✅ (default)
- `medium`: ~95% accuracy, slower
- `large-v3`: ~97% accuracy, slowest

## Language Support

```bash
# English (default)
speechy-transcribe

# Spanish
speechy-transcribe --language es

# French
speechy-transcribe --language fr

# List all supported languages
speechy-transcribe --list-languages
```

## Output Directory

```bash
# Default output directory (./output)
speechy-transcribe

# Custom output directory
speechy-transcribe --output-dir ~/Documents/transcripts

# Desktop
speechy-transcribe --output-dir ~/Desktop/voice-notes
```

## Complete Examples

```bash
# Quick transcription (interactive device selection)
speechy-transcribe

# Auto-select device, skip prompt
speechy-transcribe --auto

# Maximum accuracy, save to Desktop
speechy-transcribe --model medium --output-dir ~/Desktop/transcripts

# Spanish transcription
speechy-transcribe --language es --auto

# Use specific microphone
speechy-transcribe --device 2

# Fast transcription for quick notes
speechy-transcribe --model tiny --auto
```

## Tips for Best Accuracy

1. **Speak clearly** at normal pace
2. **Reduce background noise** - Use a quiet environment
3. **Use better model** - `--model medium` for important transcriptions
4. **Speak naturally** - Don't rush or speak too slowly
5. **Wait before pressing Enter** - Give it a second after finishing
6. **Check microphone level** - Speak 6-12 inches from mic

## Troubleshooting

### Low accuracy?
- Use a larger model: `--model medium`
- Speak more clearly
- Reduce background noise
- Check if correct microphone is selected

### No audio recorded?
- Check microphone permissions in System Preferences
- Try different microphone: `speechy-transcribe --list-devices`
- Verify microphone is working in other apps

### Wrong microphone being used?
- Use interactive selection (don't use `--auto`)
- Or specify directly: `--device 2`

## Output Files

Each session creates:
- `transcript_YYYYMMDD_HHMMSS.txt` - Your transcription
- `audio_YYYYMMDD_HHMMSS.wav` - Audio recording (16kHz mono)

Files are saved in `./output/` by default.

## Keyboard Shortcuts

- **Enter** - Stop recording and transcribe
- **Ctrl+C** - Cancel recording
