# Clipper
An Automated match highlighter that Clips a full match using on the basis of audiospikes by the commentator and visual cues 
We will put a Video prevew or UI screenshot 
This project uses  whisper and librosa ro process the audio and detect key moments with excitement peaks and keywords from commentators 
and OpenCv for visual processing where the clips from scorebaors and net motion of the audience is detected 
Project Overview

Processing full 90-minute soccer broadcasts to create manual highlights is time-consuming. This project automates highlight extraction by combining **audio excitement detection** (commentator volume spikes + speech recognition) with **computer vision motion analysis** to slice and stitch the most dramatic moments of a match automatically.

### Key Features
* 🎙️ **Audio Excitement Detection:** Analyzes RMS audio energy using `librosa` to locate crowd roars and commentator volume spikes.
* 🗣️ **Whisper Keyword Triggering:** Uses OpenAI's Whisper to transcribe audio segments around volume peaks, verifying contextual keywords ("GOAL!", "CHANCE!", "UNBELIEVABLE!").
* 👁️ **OpenCV Motion Analytics:** Scans video frames for rapid optical motion spikes (e.g., goal celebrations, rapid camera panning).
* ✂️ **Automatic Video Clipping:** Extracts and concatenates multi-modal match events into a continuous `.mp4` highlight reel using `moviepy`.
* 💻 **Streamlit Dashboard:** Interactive, lightweight UI to upload video, tune detection parameters, and preview generated highlights.

  ## 🏗️ System Architecture
  ## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Frontend / UI:** Streamlit
* **Computer Vision:** OpenCV (`opencv-python-headless`)
* **Audio & Speech Recognition:** OpenAI Whisper, Librosa
* **Video Editing Pipeline:** MoviePy, NumPy

---

## 🚀 Getting Started

### Prerequisites
* Python 3.10 or higher
* [FFmpeg](https://ffmpeg.org/) installed on your system path (required for video processing)

### Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/fifa-highlight-generator.git](https://github.com/your-username/fifa-highlight-generator.git)
   cd fifa-highlight-generator


