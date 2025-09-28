# 🎙️ STT Toolkit: Speech-to-Text Magic with AI 🧠

![STT Toolkit](https://img.shields.io/badge/STT-Toolkit-blue?style=for-the-badge&logo=microphone&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-green?style=for-the-badge&logo=python&logoColor=white)
![AssemblyAI](https://img.shields.io/badge/AssemblyAI-Integrated-orange?style=for-the-badge&logo=assembly&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-Powered-red?style=for-the-badge&logo=openai&logoColor=white)

Welcome to the **STT Toolkit**! 🚀 This is your ultimate playground for everything speech-to-text, powered by cutting-edge AI technologies. Whether you're building a real-time voice assistant, analyzing podcast sentiments, or just experimenting with audio processing, this toolkit has got you covered!

## ✨ Features

Dive into a world of audio wonders:

- **🎤 Real-Time Virtual Assistant**: Talk to your computer and get instant AI-powered responses using AssemblyAI and OpenAI!
- **🎧 Podcast Analyzer**: Extract insights, chapters, and more from your favorite podcasts.
- **😊 Audio Sentiment Analysis**: Analyze emotions in audio files, including YouTube videos.
- **🔊 Basic Audio Handling**: Record from mic, load MP3s, create mashups, and explore WAV files.
- **📝 General Transcribing**: Transcribe any audio file effortlessly.

## 🛠️ Installation

Get started in a flash! ⚡

1. **Clone the repo**:
   ```bash
   git clone https://github.com/yourusername/STT-Toolkit.git
   cd STT-Toolkit
   ```

2. **Install dependencies** (using pip or poetry - your choice!):
   ```bash
   pip install -r requirements.txt
   ```
   *Note: Make sure to add your API keys in the respective `api_secrets.py` files!*

3. **Set up your secrets**:
   - For AssemblyAI: Get your API key from [AssemblyAI](https://www.assemblyai.com/)
   - For ListenNotes: Grab it from [ListenNotes](https://www.listennotes.com/)
   - For OpenAI: Head to [OpenAI API](https://platform.openai.com/)

## 🚀 Usage

### Real-Time Voice Assistant
```python
cd virtual_assistant
python main.py
```
Speak into your mic and watch the magic happen! 🎉

### Transcribe Audio
```python
cd transcribing
python main.py
```
Upload your audio and get instant transcripts.

### Analyze Podcasts
```python
cd podcast_analyzer
python main.py
```
Uncover the hidden gems in podcasts!

### Sentiment from Audio
```python
cd audio_sentiment_analysis
python main.py
```
Feel the vibes! 😎

### Audio Basics
Explore the `basics/` folder for fun audio experiments.

## 📁 Project Structure

```
STT/
├── virtual_assistant/     # 🗣️ Real-time AI assistant
├── podcast_analyzer/      # 🎙️ Podcast insights
├── audio_sentiment_analysis/  # 😃 Emotion detector
├── transcribing/          # 📝 General transcription
├── basics/                # 🔊 Audio fundamentals
└── README.md              # 📖 You are here!
```

## 🤝 Contributing

Love this project? Want to add more features? 🎯

1. Fork the repo
2. Create a feature branch: `git checkout -b awesome-feature`
3. Commit your changes: `git commit -m 'Add some awesome feature'`
4. Push to the branch: `git push origin awesome-feature`
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Powered by [AssemblyAI](https://www.assemblyai.com/) for speech recognition
- Enhanced with [OpenAI](https://openai.com/) for intelligent responses
- Thanks to [ListenNotes](https://www.listennotes.com/) for podcast data

---

**Happy coding! 🎈 If you find this toolkit helpful, give it a ⭐ star!**