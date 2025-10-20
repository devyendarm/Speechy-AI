# Speechy Transcribe

High-accuracy voice transcription tool. Record your voice, press Enter, get instant transcription.

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## Features

- 🎤 **Simple Recording** - Press Enter to stop and transcribe
- 📝 **High Accuracy** - Powered by Whisper models via faster-whisper
- 💾 **Auto-Save** - Saves transcript and audio files
- 🌍 **17 Languages** - Multi-language support
- 🚀 **Fast** - Optimized with CTranslate2
- 🖥️ **Cross-Platform** - macOS, Linux, Windows
- 🔒 **Privacy** - Runs 100% locally

## Quick Start

### macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -e .

speechy-transcribe
```

### Windows

```cmd
python -m venv venv
venv\Scripts\activate
pip install -e .

speechy-transcribe
```

## How It Works

1. Run `speechy-transcribe`
2. Select your microphone
3. 🎤 Speak into microphone
4. ⏎ Press ENTER when done
5. 🤖 Get instant transcription
6. 💾 Files auto-saved to `./output/`

## Usage Examples

```bash
# Basic usage
speechy-transcribe

# Auto-select microphone (skip prompt)
speechy-transcribe --auto

# Better accuracy
speechy-transcribe --model medium

# Different language
speechy-transcribe --language es

# Custom output folder
speechy-transcribe --output-dir ~/Desktop/notes

# List available microphones
speechy-transcribe --list-devices

# Use specific microphone
speechy-transcribe --device 1
```

## Models

| Model | Accuracy | Speed | Use Case |
|-------|----------|-------|----------|
| tiny | ~85% | ⚡️⚡️⚡️ | Quick notes |
| base | ~90% | ⚡️⚡️ | General use |
| small | ~93% | ⚡️ | **Default** |
| medium | ~95% | 🐢 | Important work |
| large-v3 | ~97% | 🐢🐢 | Professional |

## Supported Languages

English, Spanish, French, German, Italian, Portuguese, Dutch, Polish, Japanese, Korean, Chinese, Russian, Turkish, Vietnamese, Thai, Arabic, Hindi

See all language codes: `speechy-transcribe --list-languages`

## Platform Support

- ✅ **macOS** - Tested on macOS 12+ (Intel & Apple Silicon)
- ✅ **Windows** - Windows 10/11 (see [WINDOWS.md](WINDOWS.md))
- ✅ **Linux** - Ubuntu 20.04+ (may need `portaudio19-dev`)

## Performance

Transcription speed on average CPU:
- **10 seconds audio** → **~2-3 seconds** (small model)
- **10 seconds audio** → **~8-12 seconds** (medium model)

## Documentation

- [SETUP.md](SETUP.md) - Detailed installation
- [USAGE.md](USAGE.md) - Complete usage guide
- [WINDOWS.md](WINDOWS.md) - Windows instructions
- [CHANGELOG.md](CHANGELOG.md) - Version history

## Requirements

- Python 3.11+
- ~500MB disk space (for models)
- Working microphone
- Internet (first run only)

## Troubleshooting

### No audio recorded
Check microphone permissions in system settings.

### Inaccurate transcription
- Use `--model medium` for better accuracy
- Speak clearly in quiet environment
- Check microphone positioning

### Slow performance
- Use `--model tiny` for faster results
- Close other applications

## License

MIT License - see [LICENSE](LICENSE)

## Built With

- [faster-whisper](https://github.com/guillaumekln/faster-whisper)
- [CTranslate2](https://github.com/OpenNMT/CTranslate2)
- OpenAI Whisper models
