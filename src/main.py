"""
Main module for audioomnitext project.
This module orchestrates the audio-to-text conversion and summarization process.
"""

import argparse
from pathlib import Path
from typing import Optional

from src.audio_processor import AudioProcessor
from src.transcriber import Transcriber
from src.summarizer import Summarizer


def main():
    """
    Main function to orchestrate the audio-to-text conversion and summarization process.
    """
    parser = argparse.ArgumentParser(description='Convert audio files to text and summarize using Qwen3-Omni model')
    parser.add_argument('input_file', type=str, help='Path to the input audio file')
    parser.add_argument('-o', '--output', type=str, help='Path for the output text file (optional)')
    parser.add_argument('--api-key', type=str, help='API key for Qwen3-Omni model (optional)')
    parser.add_argument('--summarize', action='store_true', help='Also generate a summary of the transcribed text')
    parser.add_argument('--max-summary-length', type=int, default=500, help='Maximum length of the summary (default: 500)')
    
    args = parser.parse_args()
    
    # Initialize components
    audio_processor = AudioProcessor()
    transcriber = Transcriber(api_key=args.api_key)
    summarizer = Summarizer()
    
    try:
        # Process audio file
        print(f"Processing audio file: {args.input_file}")
        
        # Transcribe audio
        print("Transcribing audio...")
        transcribed_text = transcriber.transcribe_audio(args.input_file)
        
        # Determine output file path
        output_path = args.output
        if not output_path:
            input_path = Path(args.input_file)
            output_path = input_path.with_suffix('.txt')
        
        # Save transcribed text
        print(f"Saving transcribed text to: {output_path}")
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(transcribed_text)
        
        # Generate summary if requested
        if args.summarize:
            print("Generating summary...")
            summary = summarizer.summarize_text(transcribed_text, max_length=args.max_summary_length)
            
            # Save summary to separate file
            summary_path = Path(output_path).with_suffix('.summary.txt')
            print(f"Saving summary to: {summary_path}")
            with open(summary_path, 'w', encoding='utf-8') as f:
                f.write(summary)
        
        print("Process completed successfully!")
        
    except Exception as e:
        print(f"Error during processing: {str(e)}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())