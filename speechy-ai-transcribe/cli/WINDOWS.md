# Windows Installation Guide

## Prerequisites

- Windows 10/11
- Python 3.11 or higher
- Working microphone

## Installation

### Step 1: Install Python

1. Download Python from [python.org](https://www.python.org/downloads/)
2. **Important**: Check "Add Python to PATH" during installation
3. Verify installation:
```cmd
python --version
```

### Step 2: Setup Speechy Transcribe

Open Command Prompt or PowerShell:

```cmd
cd speechy-cli

python -m venv venv

venv\Scripts\activate

pip install -e .
```

## Usage

### Activate Environment (Every Time)

```cmd
cd speechy-cli
venv\Scripts\activate
```

### Run Transcription

```cmd
speechy-transcribe
```

Or use the batch file:
```cmd
run.bat
```

## Windows-Specific Notes

### Microphone Permissions

1. Settings → Privacy → Microphone
2. Enable "Allow apps to access your microphone"
3. Enable for Python or Terminal

### Common Issues

**"Python not found"**
- Reinstall Python with "Add to PATH" checked
- Or use full path: `C:\Users\YourName\AppData\Local\Programs\Python\Python311\python.exe`

**"sounddevice error"**
- Install PortAudio (usually handled automatically by pip)
- If issues persist: `pip install sounddevice --force-reinstall`

**"No audio devices found"**
- Check microphone is plugged in
- Run: `speechy-transcribe --list-devices`
- Check Windows Sound settings

**Slow performance**
- Use smaller model: `speechy-transcribe --model tiny`
- Close other applications
- Ensure Python is 64-bit version

## Performance on Windows

- **tiny model**: ~2-3 seconds for 1 minute of audio
- **small model**: ~5-7 seconds for 1 minute of audio
- **medium model**: ~10-15 seconds for 1 minute of audio

## Creating Desktop Shortcut (Optional)

1. Create a new file: `Speechy.bat`
2. Add this content:
```cmd
@echo off
cd /d "%~dp0speechy-cli"
call venv\Scripts\activate
speechy-transcribe --auto
pause
```
3. Double-click to run

## Uninstallation

```cmd
deactivate
cd ..
rmdir /s speechy-cli
```

