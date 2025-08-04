# main.py

from modulos.audio_handler import falar, ouvir_comando
from modulos.command_handler import executar_comando
import time

def rodar_assistente():
    """Função principal que inicia e mantém o assistente em execução."""
    try:
        # Cumprimento inicial
        falar("Assistente virtual iniciado. Aguardando seu comando.")
        
        while True:
            # 1. Ouve o comando do usuário
            comando = ouvir_comando()
            
            # 2. Se um comando foi ouvido, processa-o
            if comando:
                # Comando para encerrar o programa
                if 'desligar' in comando or 'parar assistente' in comando:
                    falar("Desligando. Até a próxima!")
                    break
                
                # 3. Tenta executar o comando
                comando_executado = executar_comando(comando)
                
                # 4. Se o comando não foi reconhecido, informa o usuário
                if not comando_executado:
                    falar("Comando não reconhecido. Você pode dizer, por exemplo: 'abrir youtube' ou 'pesquisar por Brasil na wikipedia'.")
            
            # Pequena pausa no loop para não sobrecarregar
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nAssistente interrompido pelo usuário.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")

if __name__ == "__main__":
    rodar_assistente()