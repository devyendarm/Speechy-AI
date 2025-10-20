# Changelog

## [0.1.0] - 2025-10-20

### Added
- Voice transcription with simple record-and-transcribe workflow
- Interactive microphone selection
- Auto-save transcript and audio files
- Support for 17 languages
- Multiple model sizes (tiny to large-v3)
- High accuracy with optimized parameters
- Audio quality validation
- Cross-platform support (macOS, Linux, Windows)

### Features
- Record audio continuously until Enter is pressed
- Automatic transcription with faster-whisper
- Saves transcript (.txt) and audio (.wav) files
- Interactive or auto microphone selection
- Configurable output directory

### Technical
- faster-whisper for optimal performance
- CPU-based processing for compatibility
- 16kHz mono audio recording
- Voice Activity Detection for better accuracy
- Optimized beam search (beam_size=5)
