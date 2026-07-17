import sys
from pathlib import Path


def require_module(name: str, install_hint: str):
    try:
        return __import__(name)
    except ImportError:
        print(f"Missing dependency: {name}")
        print(f"Install it with: python -m pip install {install_hint}")
        sys.exit(1)


def load_models():
    whisper = require_module("whisper", "openai-whisper")
    require_module("transformers", "transformers")
    from transformers import pipeline

    print("Loading AI models...")
    speech_model = whisper.load_model("base")
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    return speech_model, summarizer


def transcribe_audio(speech_model, audio_path: Path) -> str:
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")

    print("Transcribing meeting...")
    result = speech_model.transcribe(str(audio_path))
    return result.get("text", "").strip()


def summarize_transcript(summarizer, transcript: str) -> str:
    print("Generating meeting notes...")
    summary = summarizer(
        transcript[:3000],
        max_length=180,
        min_length=70,
        do_sample=False,
    )
    return summary[0].get("summary_text", "").strip()


def save_notes(transcript: str, notes: str, output_path: Path):
    output_path.write_text(
        "===== Meeting Transcript =====\n\n"
        f"{transcript}\n\n"
        "===== Meeting Notes =====\n\n"
        f"{notes}\n",
        encoding="utf-8",
    )
    print(f"Meeting notes saved successfully to {output_path}")


def main():
    audio_file = Path("meeting.mp3")
    output_file = Path("meeting_notes.txt")

    speech_model, summarizer = load_models()
    transcript = transcribe_audio(speech_model, audio_file)

    print("\nTranscript:\n")
    print(transcript)

    notes = summarize_transcript(summarizer, transcript)

    print("\nMeeting Notes\n")
    print(notes)

    save_notes(transcript, notes, output_file)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Error: {exc}")
        sys.exit(1)
