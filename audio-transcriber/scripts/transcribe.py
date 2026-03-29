#!/usr/bin/env python3
"""
Audio Transcriber v1.2.1
Transcribes audio to text and generates meeting minutes/summaries using LLM.
"""

import os
import sys
import json
import subprocess
import shutil
from datetime import datetime
from pathlib import Path

# Rich for beautiful terminal output
try:
    from rich.console import Console
    from rich.prompt import Prompt
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
    from rich import print as rprint
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    print("⚠️  Installing rich for better UI...")
    subprocess.run([sys.executable, "-m", "pip", "install", "--user", "rich"], check=False)
    from rich.console import Console
    from rich.prompt import Prompt
    from rich.panel import Panel
    from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
    from rich import print as rprint

# tqdm for progress bars
try:
    from tqdm import tqdm
except ImportError:
    print("⚠️  Installing tqdm for progress bars...")
    subprocess.run([sys.executable, "-m", "pip", "install", "--user", "tqdm"], check=False)
    from tqdm import tqdm

# Whisper engines
try:
    from faster_whisper import WhisperModel
    TRANSCRIBER = "faster-whisper"
except ImportError:
    try:
        import whisper
        TRANSCRIBER = "whisper"
    except ImportError:
        print("❌ No transcription engine found!")
        print("   Install: pip install faster-whisper")
        sys.exit(1)

console = Console()

# Default RISEN-framework prompt template for meeting processing
DEFAULT_MEETING_PROMPT = """
Role: You are a professional transcriptionist specializing in documentation.

Instructions: Transform the provided transcription into a structured, professional document.

Steps:
1. Identify the content type (meeting, lecture, interview, etc.)
2. Extract main topics and key points
3. Identify participants/speakers (if applicable)
4. Extract decisions made and action items (if a meeting)
5. Organize into an appropriate format with clear sections
6. Use Markdown for professional formatting

End Goal: A well-structured, readable, and distribution-ready final document.

Narrowing:
- Maintain objectivity and clarity
- Preserve important context
- Use appropriate Markdown formatting
- Include relevant timestamps where applicable
"""


def detect_cli_tool():
    """Detect which LLM CLI is available (claude > gh copilot)."""
    if shutil.which('claude'):
        return 'claude'
    elif shutil.which('gh'):
        result = subprocess.run(['gh', 'copilot', '--version'],
                                capture_output=True, text=True)
        if result.returncode == 0:
            return 'gh-copilot'
    return None


def handle_prompt_workflow(user_prompt, transcript):
    """
    Manage the prompt selection workflow.

    Scenario A: User provided a prompt -> use it as-is.
    Scenario B: No prompt -> ask whether to process with LLM; if yes, use DEFAULT_MEETING_PROMPT.

    Returns:
        str: Final prompt to use, or None if user declined LLM processing.
    """
    if user_prompt:
        console.print("\n[cyan]📝 Using provided prompt[/cyan]")
        console.print(Panel(user_prompt[:300] + ("..." if len(user_prompt) > 300 else ""),
                           title="Prompt", border_style="dim"))
        return user_prompt

    # No prompt provided — ask whether to process with LLM
    console.print("\n[yellow]⚠️  No prompt provided.[/yellow]")
    console.print("I can process the transcript with an LLM to generate structured meeting minutes.")

    generate = Prompt.ask(
        "\n💡 Process transcript with LLM?",
        choices=["y", "n"],
        default="y"
    )

    if generate == "n":
        console.print("[dim]✅ OK, saving transcript only (no LLM processing)[/dim]")
        return None

    console.print("[dim]Using default meeting minutes prompt...[/dim]")
    return DEFAULT_MEETING_PROMPT


def process_with_llm(transcript, prompt, cli_tool='claude', timeout=300):
    """
    Process transcript with LLM using the provided prompt.

    Args:
        transcript: Transcribed text
        prompt: Instructions for how to process the transcript
        cli_tool: 'claude' or 'gh-copilot'
        timeout: Timeout in seconds

    Returns:
        str: Processed meeting minutes/summary, or None on failure
    """
    full_prompt = f"{prompt}\n\n---\n\nTranscription:\n\n{transcript}"

    try:
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            transient=True
        ) as progress:
            progress.add_task(description=f"🤖 Processing with {cli_tool}...", total=None)

            if cli_tool == 'claude':
                result = subprocess.run(
                    ['claude', '-'],
                    input=full_prompt,
                    capture_output=True,
                    text=True,
                    timeout=timeout
                )
            elif cli_tool == 'gh-copilot':
                result = subprocess.run(
                    ['gh', 'copilot', 'suggest', '-t', 'shell', full_prompt],
                    capture_output=True,
                    text=True,
                    timeout=timeout
                )
            else:
                raise ValueError(f"Unknown CLI tool: {cli_tool}")

        if result.returncode == 0:
            return result.stdout.strip()
        else:
            console.print(f"[red]❌ Error processing with {cli_tool}[/red]")
            console.print(f"[dim]{result.stderr[:200]}[/dim]")
            return None

    except subprocess.TimeoutExpired:
        console.print(f"[red]❌ Timeout after {timeout}s[/red]")
        return None
    except Exception as e:
        console.print(f"[red]❌ Error: {e}[/red]")
        return None


def transcribe_audio(audio_file, model="base"):
    """
    Transcribe audio using Whisper with a progress bar.

    Returns:
        dict: {language, duration, segments: [{start, end, text}]}
    """
    console.print(f"\n[cyan]🎙️  Transcribing audio with {TRANSCRIBER}...[/cyan]")

    try:
        if TRANSCRIBER == "faster-whisper":
            model_obj = WhisperModel(model, device="cpu", compute_type="int8")
            segments, info = model_obj.transcribe(
                audio_file,
                language=None,
                vad_filter=True,
                word_timestamps=True
            )

            data = {
                "language": info.language,
                "language_probability": round(info.language_probability, 2),
                "duration": info.duration,
                "segments": []
            }

            console.print("[dim]Processing segments...[/dim]")
            for segment in tqdm(segments, desc="Segments", unit="seg"):
                data["segments"].append({
                    "start": round(segment.start, 2),
                    "end": round(segment.end, 2),
                    "text": segment.text.strip()
                })

        else:  # original whisper
            import whisper
            model_obj = whisper.load_model(model)
            result = model_obj.transcribe(audio_file, word_timestamps=True)

            data = {
                "language": result["language"],
                "duration": result["segments"][-1]["end"] if result["segments"] else 0,
                "segments": result["segments"]
            }

        console.print(f"[green]✅ Transcription complete! Language: {data['language'].upper()}[/green]")
        console.print(f"[dim]   {len(data['segments'])} segments processed[/dim]")

        return data

    except Exception as e:
        console.print(f"[red]❌ Transcription error: {e}[/red]")
        sys.exit(1)


def save_outputs(transcript_text, summary_text, audio_file, output_dir="."):
    """
    Save transcript and summary to timestamped .md files.

    Returns:
        tuple: (transcript_path, summary_path or None)
    """
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")

    # Always save transcript
    transcript_filename = f"transcript-{timestamp}.md"
    transcript_path = Path(output_dir) / transcript_filename

    with open(transcript_path, 'w', encoding='utf-8') as f:
        f.write(transcript_text)

    console.print(f"[green]✅ Transcript saved:[/green] {transcript_filename}")

    # Save summary if present
    summary_path = None
    if summary_text:
        summary_filename = f"summary-{timestamp}.md"
        summary_path = Path(output_dir) / summary_filename

        with open(summary_path, 'w', encoding='utf-8') as f:
            f.write(summary_text)

        console.print(f"[green]✅ Summary saved:[/green] {summary_filename}")

    return str(transcript_path), str(summary_path) if summary_path else None


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description="Audio Transcriber v1.2.1")
    parser.add_argument("audio_file", help="Audio file to transcribe")
    parser.add_argument("--prompt", help="Custom prompt for processing the transcript")
    parser.add_argument("--model", default="base", help="Whisper model (tiny/base/small/medium/large)")
    parser.add_argument("--output-dir", default=".", help="Output directory")

    args = parser.parse_args()

    if not os.path.exists(args.audio_file):
        console.print(f"[red]❌ File not found: {args.audio_file}[/red]")
        sys.exit(1)

    console.print("[bold cyan]🎵 Audio Transcriber v1.2.1[/bold cyan]\n")

    # Step 1: Transcribe
    transcription_data = transcribe_audio(args.audio_file, model=args.model)

    # Build transcript text
    transcript_text = f"# Audio Transcription\n\n"
    transcript_text += f"**File:** {Path(args.audio_file).name}\n"
    transcript_text += f"**Language:** {transcription_data['language'].upper()}\n"
    transcript_text += f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    transcript_text += "---\n\n## Full Transcription\n\n"

    for seg in transcription_data["segments"]:
        start_min = int(seg["start"] // 60)
        start_sec = int(seg["start"] % 60)
        end_min = int(seg["end"] // 60)
        end_sec = int(seg["end"] % 60)
        transcript_text += f"**[{start_min:02d}:{start_sec:02d} → {end_min:02d}:{end_sec:02d}]**  \n{seg['text']}\n\n"

    # Step 2: Detect CLI
    cli_tool = detect_cli_tool()

    if not cli_tool:
        console.print("\n[yellow]⚠️  No AI CLI detected (Claude or GitHub Copilot)[/yellow]")
        console.print("[dim]ℹ️  Saving transcript only...[/dim]")

        save_outputs(transcript_text, None, args.audio_file, args.output_dir)

        console.print("\n[cyan]💡 To generate a summary:[/cyan]")
        console.print("  - Install Claude CLI: pip install claude-cli")
        console.print("  - Or install GitHub Copilot CLI: gh extension install github/gh-copilot")
        return

    console.print(f"\n[green]✅ CLI detected: {cli_tool}[/green]")

    # Step 3: Prompt workflow
    final_prompt = handle_prompt_workflow(args.prompt, transcript_text)

    if final_prompt is None:
        save_outputs(transcript_text, None, args.audio_file, args.output_dir)
        return

    # Step 4: Process with LLM
    summary_text = process_with_llm(transcript_text, final_prompt, cli_tool)

    if summary_text:
        console.print("[green]✅ Summary generated successfully![/green]")
    else:
        console.print("[yellow]⚠️  Failed to generate summary, saving transcript only[/yellow]")

    # Step 5: Save files
    console.print("\n[cyan]💾 Saving files...[/cyan]")
    save_outputs(transcript_text, summary_text, args.audio_file, args.output_dir)

    console.print("\n[bold green]✅ Done![/bold green]")


if __name__ == "__main__":
    main()
