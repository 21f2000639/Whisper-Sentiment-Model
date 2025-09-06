# 🎙️ Audio Feedback App

This project demonstrates an **AI-driven workflow** for analyzing audio files.  
It performs the following steps:

1. **Upload Audio**  
   - A user uploads an audio file (`.mp3` / `.wav`) via the FastAPI endpoint.  

2. **Transcription** (using Whisper)  
   - The audio is converted into raw waveform with `ffmpeg`.  
   - OpenAI’s **Whisper** model generates a text transcript of the audio.  

3. **Sentiment Analysis** (using Hugging Face Transformers)  
   - The transcript text is passed into a sentiment analysis pipeline.  
   - The system classifies the sentiment as **positive, negative, or neutral**.  
   - A confidence score is included along with feedback.  

4. **Structured JSON Response**  
   - Both the **transcript** and **sentiment analysis** are combined into a JSON response.  
   

5. **Logging**  
   - Every request creates a log file in the `logs/` folder.  
   - Log file includes:
     - Timestamp
     - Transcript
     - Sentiment results  
   - Example log file: `logs/20250906_140500_sentiment.json`

---

## 🚀 Features
- Automatic transcription of audio files 🎧  
- Sentiment classification 😊  
- JSON-based API response for frontend integration  
- Logging for transparency & traceability  

---