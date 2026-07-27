# AI Twin — Simple Architecture Guide

This document explains how your **AI Twin** works in a simple, easy-to-understand way.

---

## 1. High-Level Flow (The 4-Step Pipeline)

When you send a message to your AI Twin, it goes through **4 simple steps** to generate an animated video response:

```mermaid
graph TD
    A["👤 1. USER INPUT<br/>(You type a message in Web UI / Terminal)"] -->|Sends message| B["🧠 2. BRAIN MODULE<br/>(Llama 3 generates text answer)"]
    B -->|Text reply| C["🗣️ 3. VOICE MODULE<br/>(Edge-TTS turns text into speech audio)"]
    C -->|Audio file| D["🎬 4. FACE MODULE<br/>(LivePortrait animates your photo with the audio)"]
    D -->|Final MP4 Video| E["🤖 5. ANIMATED AI TWIN<br/>(Plays video response back to you!)"]
```

---

## 2. How the 4 Components Work Together

| Step | Module | File | Plain English Description |
| :---: | :--- | :--- | :--- |
| **1** | **User Interface** | `ui.py` / `main.py` | Catches your message from the browser dashboard or terminal. |
| **2** | **Brain** | `modules/brain.py` | Asks your local **Llama 3** AI model (via Ollama) to answer like Kapil. |
| **3** | **Voice** | `modules/voice.py` | Takes the text answer and speaks it out loud using **Edge-TTS**. |
| **4** | **Face Animation** | `modules/face.py` | Takes your photo (`my_portrait.jpg`), animates your face using **LivePortrait**, and attaches the voice audio using **FFmpeg**. |

---

## 3. Step-by-Step Request Flow

Here is what happens behind the scenes every time you type a question:

```mermaid
sequenceDiagram
    autonumber
    actor User as 👤 You
    participant App as 💻 Web App
    participant Brain as 🧠 Brain (Llama 3)
    participant Voice as 🗣️ Voice (Speech)
    participant Face as 🎬 Face (LivePortrait)

    User->>App: Types: "What projects are you working on?"
    
    rect rgb(240, 248, 255)
        App->>Brain: 1. Generate text answer
        Brain-->>App: "Working on my AI Twin right now..."
    end

    rect rgb(255, 245, 238)
        App->>Voice: 2. Turn text into audio
        Voice-->>App: Saves "audio.wav"
    end

    rect rgb(240, 255, 240)
        App->>Face: 3. Animate photo + merge audio
        Face-->>App: Saves "twin_video.mp4"
    end

    App-->>User: Displays text reply, plays voice, & renders animated video!
```

---

## 4. Problems & Trade-offs of Open-Source Models Used

Using open-source models keeps this project **100% free and private**, but here are the 3 main trade-offs:

### 1. 🧠 Brain (Local Llama 3)
* **Pros**: Completely private, no monthly API subscription fees.
* **Problem**: Needs a strong computer with a dedicated graphics card (GPU). On basic computers, it can take 5–10 seconds to generate a response.

### 2. 🗣️ Voice (Edge-TTS)
* **Pros**: Free, instant, and high quality (`en-IN-PrabhatNeural`).
* **Problem**: Uses a generic AI voice actor. It does not automatically clone your exact personal voice cadence unless you upgrade to a voice cloning service (like Fish Audio or ElevenLabs).

### 3. 🎬 Face Animation (LivePortrait)
* **Pros**: Animates head movement, expressions, and blinking from a single 2D photo.
* **Problem**: LivePortrait transfers movements from a **driver video**, not directly from audio. If the AI's answer is longer than your driver video, the video will freeze while the audio keeps playing.

---

## 5. Quick Summary Table

| Module | Tool / Model | Runs On | Main Output | Main Challenge |
| :--- | :--- | :--- | :--- | :--- |
| **Brain** | Ollama + Llama 3 | Your Computer | Text Reply | Needs decent computer hardware |
| **Voice** | Edge-TTS | Free Web Service | Spoken Audio | Generic AI voice, not a personal clone |
| **Face** | LivePortrait + FFmpeg | Your Computer GPU | Video (`.mp4`) | Driven by video length, not audio duration |
