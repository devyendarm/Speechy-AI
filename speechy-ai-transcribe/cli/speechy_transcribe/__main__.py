#!/usr/bin/env python3
import os
import sys
import platform
import time
import wave
from pathlib import Path
from datetime import datetime
from typing import Optional
import numpy as np
import sounddevice as sd
import webrtcvad
import click
from faster_whisper import WhisperModel


LANGUAGES = {
    'en': 'English', 'es': 'Spanish', 'fr': 'French', 'de': 'German',
    'it': 'Italian', 'pt': 'Portuguese', 'nl': 'Dutch', 'pl': 'Polish',
    'ja': 'Japanese', 'ko': 'Korean', 'zh': 'Chinese', 'ru': 'Russian',
    'tr': 'Turkish', 'vi': 'Vietnamese', 'th': 'Thai', 'ar': 'Arabic', 'hi': 'Hindi'
}


class AudioRecorder:
    def __init__(self, output_dir: Path):
        self.sample_rate = 16000
        self.recording = []
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.transcript_file = self.output_dir / f"transcript_{timestamp}.txt"
        self.audio_file = self.output_dir / f"audio_{timestamp}.wav"
        self.transcript_fp = open(self.transcript_file, 'w', encoding='utf-8')
        
    def audio_callback(self, indata, frames, time_info, status):
        self.recording.append(indata.copy())
    
    def get_audio_array(self) -> Optional[np.ndarray]:
        if not self.recording:
            return None
        return np.concatenate(self.recording, axis=0).flatten()
    
    def save_audio(self) -> bool:
        try:
            audio_data = self.get_audio_array()
            if audio_data is None or len(audio_data) == 0:
                return False
            
            with wave.open(str(self.audio_file), 'wb') as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(self.sample_rate)
                audio_int16 = (audio_data * 32767).astype(np.int16)
                wf.writeframes(audio_int16.tobytes())
            return True
        except Exception:
            return False
    
    def close(self):
        self.transcript_fp.close()
        self.save_audio()
        print("\n" + "="*70)
        print("Transcription saved to:")
        print(f"  {self.transcript_file}")
        print("\nAudio recording saved to:")
        print(f"  {self.audio_file}")
        print("="*70)


def transcribe_audio(model: WhisperModel, audio_data: np.ndarray, language: str = "en") -> Optional[str]:
    try:
        segments, info = model.transcribe(
            audio_data,
            language=language,
            beam_size=5,
            temperature=0.0,
            compression_ratio_threshold=2.4,
            log_prob_threshold=-1.0,
            no_speech_threshold=0.6,
            condition_on_previous_text=False,
            word_timestamps=False,
            vad_filter=False
        )
        
        text_segments = [segment.text.strip() for segment in segments if segment.text.strip()]
        
        if not text_segments:
            return None
        
        full_text = " ".join(text_segments)
        return full_text.strip() if full_text else None
    
    except Exception as e:
        print(f"Error during transcription: {e}", file=sys.stderr)
        return None


def select_audio_device(auto_select: bool = False) -> Optional[int]:
    try:
        devices = sd.query_devices()
        input_devices = [(i, dev) for i, dev in enumerate(devices) if dev['max_input_channels'] > 0]
        
        if not input_devices:
            return None
        
        if len(input_devices) == 1:
            device_id, dev = input_devices[0]
            print(f"Using: {dev['name']}")
            return device_id
        
        print("\nAvailable microphones:")
        for idx, (device_id, dev) in enumerate(input_devices):
            default_marker = " (default)" if device_id == sd.default.device[0] else ""
            print(f"  {idx + 1}. {dev['name']}{default_marker}")
        print()
        
        if auto_select:
            for device_id, dev in input_devices:
                if 'macbook' in dev['name'].lower() or 'built-in' in dev['name'].lower():
                    print(f"Auto-selected: {dev['name']}")
                    return device_id
            
            default_id = sd.default.device[0]
            if default_id is not None:
                for device_id, dev in input_devices:
                    if device_id == default_id:
                        print(f"Using default: {dev['name']}")
                        return device_id
            
            return input_devices[0][0]
        
        while True:
            try:
                choice = input("Select microphone (enter number, or press Enter for default): ").strip()
                
                if not choice:
                    for device_id, dev in input_devices:
                        if 'macbook' in dev['name'].lower() or 'built-in' in dev['name'].lower():
                            print(f"Selected: {dev['name']}")
                            return device_id
                    
                    default_id = sd.default.device[0]
                    if default_id is not None:
                        for device_id, dev in input_devices:
                            if device_id == default_id:
                                print(f"Selected: {dev['name']}")
                                return device_id
                    
                    device_id, dev = input_devices[0]
                    print(f"Selected: {dev['name']}")
                    return device_id
                
                choice_num = int(choice)
                if 1 <= choice_num <= len(input_devices):
                    device_id, dev = input_devices[choice_num - 1]
                    print(f"Selected: {dev['name']}")
                    return device_id
                else:
                    print(f"Please enter a number between 1 and {len(input_devices)}")
            
            except ValueError:
                print("Please enter a valid number")
            except EOFError:
                for device_id, dev in input_devices:
                    if 'macbook' in dev['name'].lower():
                        return device_id
                return input_devices[0][0]
            except KeyboardInterrupt:
                print("\nCancelled")
                sys.exit(0)
        
    except Exception:
        return None


@click.command()
@click.option("--model", default="small", 
              type=click.Choice(["tiny", "base", "small", "medium", "large-v3"]),
              help="Model size")
@click.option("--language", default="en",
              type=click.Choice(list(LANGUAGES.keys())),
              help="Language code")
@click.option("--device", type=int, default=None, 
              help="Audio device ID")
@click.option("--output-dir", type=click.Path(), default="./output",
              help="Output directory")
@click.option("--auto", is_flag=True,
              help="Auto-select microphone")
@click.option("--list-devices", is_flag=True, 
              help="List audio devices")
@click.option("--list-languages", is_flag=True,
              help="List supported languages")
def main(model, language, device, output_dir, auto, list_devices, list_languages):
    """Voice transcription tool. Record, press Enter, get transcript."""
    
    if list_languages:
        print("\nSupported languages:")
        for code, name in sorted(LANGUAGES.items()):
            print(f"  {code:4s} - {name}")
        print()
        return
    
    if list_devices:
        try:
            devices = sd.query_devices()
            print("\nAvailable audio input devices:")
            for i, dev in enumerate(devices):
                if dev['max_input_channels'] > 0:
                    default_marker = " (default)" if i == sd.default.device[0] else ""
                    print(f"  {i:2d}: {dev['name']}{default_marker}")
            print()
        except Exception as e:
            print(f"Error listing devices: {e}")
            sys.exit(1)
        return
    
    if device is None:
        device = select_audio_device(auto_select=auto)
        if device is None:
            print("Error: No audio input device available")
            sys.exit(1)
        print()
    
    try:
        dev_info = sd.query_devices(device)
        if dev_info['max_input_channels'] == 0:
            print(f"Error: Device {device} has no input channels")
            sys.exit(1)
    except Exception as e:
        print(f"Error: Invalid device {device}")
        sys.exit(1)
    
    model_path = Path(__file__).parent.parent / "models"
    model_path.mkdir(parents=True, exist_ok=True)
    
    print(f"Loading {model} model for {LANGUAGES[language]}...")
    try:
        whisper_model = WhisperModel(
            model_size_or_path=model,
            device="cpu",
            compute_type="int8",
            download_root=str(model_path),
            num_workers=4
        )
        print("✓ Model loaded\n")
    except Exception as e:
        print(f"Error loading model: {e}")
        sys.exit(1)
    
    output_path = Path(output_dir).resolve()
    recorder = AudioRecorder(output_path)
    
    print("="*70)
    print("  Voice Transcription")
    print("="*70)
    print(f"  Device: {dev_info['name']}")
    print(f"  Language: {LANGUAGES[language]}")
    print(f"  Model: {model}")
    print(f"  Output: {output_path}")
    print("="*70)
    print()
    print("🎤 Recording... Speak now!")
    print()
    print("   Press ENTER when done")
    print("   (Ctrl+C to cancel)")
    print()
    print("-"*70)
    print()
    
    try:
        with sd.InputStream(
            device=device,
            channels=1,
            samplerate=recorder.sample_rate,
            dtype=np.float32,
            callback=recorder.audio_callback,
            blocksize=4096
        ):
            try:
                input()
            except EOFError:
                print("Non-interactive mode: Recording for 30 seconds...")
                time.sleep(30)
        
        print()
        print("⏹️  Recording stopped")
        print()
        
        audio_data = recorder.get_audio_array()
        
        if audio_data is None or len(audio_data) == 0:
            print("❌ No audio recorded")
            sys.exit(0)
        
        duration = len(audio_data) / recorder.sample_rate
        print(f"📊 Duration: {duration:.1f}s")
        
        avg_volume = np.abs(audio_data).mean()
        
        if avg_volume < 0.001:
            print("❌ Audio too quiet. Check microphone permissions.")
            sys.exit(1)
        
        print(f"📈 Level: {avg_volume:.4f}")
        print()
        print("🤖 Transcribing...")
        
        transcript = transcribe_audio(whisper_model, audio_data, language)
        
        if transcript and len(transcript) > 0:
            print()
            print("="*70)
            print("  TRANSCRIPT")
            print("="*70)
            print()
            print(transcript)
            print()
            print("="*70)
            
            with open(recorder.transcript_file, 'w', encoding='utf-8') as f:
                f.write(transcript)
            
            recorder.save_audio()
            
            print()
            print("✅ Saved:")
            print(f"   📝 {recorder.transcript_file}")
            print(f"   🎵 {recorder.audio_file}")
            print()
        else:
            print()
            print("❌ No speech detected")
            print()
    
    except KeyboardInterrupt:
        print("\n\n❌ Cancelled")
        sys.exit(0)
    
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
