# modulos/audio_handler.py

import speech_recognition as sr
from gtts import gTTS
import pygame
import os
import time

# Função para o assistente falar, usando pygame
def falar(texto):
    """Converte o texto em áudio e o reproduz usando pygame."""
    print(f"Assistente: {texto}")
    try:
        tts = gTTS(text=texto, lang='pt-br')
        arquivo_audio = 'resposta_temp.mp3'
        tts.save(arquivo_audio)
        
        pygame.mixer.init()
        pygame.mixer.music.load(arquivo_audio)
        pygame.mixer.music.play()
        
        while pygame.mixer.music.get_busy():
            time.sleep(0.5)
            
        pygame.mixer.quit()
        
        # Pausa para garantir que o arquivo não está mais em uso pelo mixer
        time.sleep(0.5)
        os.remove(arquivo_audio)
        
    except Exception as e:
        print(f"ERRO no módulo de fala: {e}")

# Função para ouvir e reconhecer a fala
def ouvir_comando():
    """Captura o áudio do microfone e o converte em texto."""
    r = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("\nOuvindo...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        r.pause_threshold = 1
        
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
            print("Reconhecendo...")
            comando = r.recognize_google(audio, language='pt-BR')
            print(f"Você disse: {comando}\n")
            return comando.lower()
        except sr.UnknownValueError:
            falar("Desculpe, não consegui entender o que você disse.")
            return None
        except sr.RequestError:
            falar("Desculpe, estou sem conexão com os serviços de reconhecimento de voz.")
            return None
        except sr.WaitTimeoutError:
            print("Nenhum comando detectado.")
            return None
        except Exception as e:
            print(f"ERRO na captura de voz: {e}")
            return None