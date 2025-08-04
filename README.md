
</details>

<br>

<details>
<summary>🇬🇧 View in English</summary>

## 🇬🇧 Virtual Assistant in Python

This project is an implementation of a basic voice-controlled virtual assistant. It can understand commands in Portuguese, process them, and perform tasks such as running searches, opening websites, and answering general questions using a local AI.

### ✅ Core Features

*   **🎙️ Speech-to-Text**: Converts user's speech into text via the microphone.
*   **🔊 Text-to-Speech**: Converts the assistant's responses into audio (Portuguese voice).
*   **🧠 Command Processing**: Identifies specific actions from the user's speech.
*   **🤖 Local Artificial Intelligence**: Uses **Ollama** with the **Llama 3** model to answer general questions, ensuring privacy and offline functionality.

### ⚙️ Implemented Commands

*   **Search Wikipedia**: "Pesquisar por *[term]* na Wikipedia"
*   **Open YouTube**: "Abrir YouTube"
*   **Find Pharmacies**: "Qual a farmácia mais próxima"
*   **General Questions**: Any other question will be answered by the Llama 3 AI.
*   **Shutdown**: "Desligar" or "Parar assistente"

### 🛠️ Tech Stack

*   **Python 3**
*   **SpeechRecognition**: For voice recognition.
*   **gTTS**: For voice synthesis (Google Text-to-Speech).
*   **Pygame**: For audio playback.
*   **Ollama**: To run large language models locally.
*   **Wikipedia-API**: For direct searches on Wikipedia.

### 🚀 How to Run the Project

1.  **Clone this repository:**
    ```bash
    git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
    ```
2.  **Install and set up Ollama:**
    *   Download and install [Ollama](https://ollama.com/).
    *   In your terminal, pull the Llama 3 model:
      ```bash
      ollama run llama3:8b
      ```
3.  **Create and activate a virtual environment:**
    ```bash
    # Inside the project folder
    python -m venv venv
    .\venv\Scripts\activate  # On Windows
    # source venv/bin/activate # On macOS/Linux
    ```
4.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
5.  **Run the assistant:**
    *   Make sure Ollama is running in the background.
    *   Execute the main script:
      ```bash
      python main.py
      ```

### 📁 Project Structure
assistente_virtual/
|
├── modulos/
| ├── init.py
| ├── audio_handler.py # Controla a fala e o áudio
| └── command_handler.py # Processa os comandos e a IA
|
├── .gitignore # Ignora arquivos desnecessários
├── main.py # Ponto de entrada do programa
├── README.md # Este arquivo
└── requirements.txt # Lista de dependências

</details>

<br>

<details>
<summary>🇬🇧 View in English</summary>

## 🇬🇧 Virtual Assistant in Python

This project is an implementation of a basic voice-controlled virtual assistant. It can understand commands in Portuguese, process them, and perform tasks such as running searches, opening websites, and answering general questions using a local AI.

### ✅ Core Features

*   **🎙️ Speech-to-Text**: Converts user's speech into text via the microphone.
*   **🔊 Text-to-Speech**: Converts the assistant's responses into audio (Portuguese voice).
*   **🧠 Command Processing**: Identifies specific actions from the user's speech.
*   **🤖 Local Artificial Intelligence**: Uses **Ollama** with the **Llama 3** model to answer general questions, ensuring privacy and offline functionality.

### ⚙️ Implemented Commands

*   **Search Wikipedia**: "Pesquisar por *[term]* na Wikipedia"
*   **Open YouTube**: "Abrir YouTube"
*   **Find Pharmacies**: "Qual a farmácia mais próxima"
*   **General Questions**: Any other question will be answered by the Llama 3 AI.
*   **Shutdown**: "Desligar" or "Parar assistente"

### 🛠️ Tech Stack

*   **Python 3**
*   **SpeechRecognition**: For voice recognition.
*   **gTTS**: For voice synthesis (Google Text-to-Speech).
*   **Pygame**: For audio playback.
*   **Ollama**: To run large language models locally.
*   **Wikipedia-API**: For direct searches on Wikipedia.

### 🚀 How to Run the Project

1.  **Clone this repository:**
    ```bash
    git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
    ```
2.  **Install and set up Ollama:**
    *   Download and install [Ollama](https://ollama.com/).
    *   In your terminal, pull the Llama 3 model:
      ```bash
      ollama run llama3:8b
      ```
3.  **Create and activate a virtual environment:**
    ```bash
    # Inside the project folder
    python -m venv venv
    .\venv\Scripts\activate  # On Windows
    # source venv/bin/activate # On macOS/Linux
    ```
4.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
5.  **Run the assistant:**
    *   Make sure Ollama is running in the background.
    *   Execute the main script:
      ```bash
      python main.py
      ```

### 📁 Project Structure
assistente_virtual/
|
├── modules/
| ├── init.py
| ├── audio_handler.py # Handles speech and audio
| └── command_handler.py # Processes commands and AI
|
├── .gitignore # Ignores unnecessary files
├── main.py # Program's entry point
├── README.md # This file
└── requirements.txt # List of dependencies