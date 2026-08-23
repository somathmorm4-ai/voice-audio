# Text-to-Speech Converter

A simple Python script that converts text to speech and saves it as an MP3 audio file using the Google Text-to-Speech (gTTS) library.

## Requirements

- Python 3.x
- gTTS library

## Installation

Install the required dependency:

```bash
pip install gTTS
```

## Usage

Run the script:

```bash
python main.py
```

The script converts the hardcoded text in `main.py` to speech and saves it as `voice.mp3` in the project directory.

## Customization

To convert your own text, edit the `text` variable in `main.py`:

```python
text = "Your custom text here"
```

You can also change the language by modifying the `lang` parameter (e.g., `"fr"` for French, `"es"` for Spanish).

##For Chinese Language
Use lang="zh-CN" for Mandarin Chinese (Simplified):
text = "你好，我的名字叫 Som Ath！"
tts = gTTS(text=text, lang="zh-CN")
Other options: zh-TW (Traditional/Taiwan), zh-HK (Cantonese/Hong Kong).
