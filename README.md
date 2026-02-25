# audioomnitext

Audio omni model project that uses the Qwen3-Omni neural network for audio file recognition and conversion to text files with subsequent summarization.

## Project Structure

```
audioomnitext/
├── src/
│   ├── __init__.py
│   ├── audio_processor.py
│   ├── transcriber.py
│   ├── summarizer.py
│   └── main.py
├── utils/
│   ├── __init__.py
│   ├── config.py
│   └── helpers.py
├── tests/
│   ├── __init__.py
│   ├── test_audio_processor.py
│   ├── test_transcriber.py
│   └── test_summarizer.py
├── requirements.txt
├── README.md
└── LICENSE
```

## Features

- Audio file processing and conversion
- Integration with Qwen3-Omni model for transcription
- Text summarization capabilities
- Command-line interface for easy usage
- Comprehensive test suite

## Usage

```bash
python src/main.py input_audio.mp3 -o output.txt --summarize
```

## Installation

```bash
pip install -r requirements.txt
```
