# modulos/command_handler.py

import webbrowser
import wikipediaapi
from modulos.audio_handler import falar

# Configurando o Wikipedia para português
wiki_wiki = wikipediaapi.Wikipedia(
    user_agent='AssistenteVirtualDesafio/1.0 (seu.email@exemplo.com)',
    language='pt'
)

def executar_comando(comando):
    """Verifica o comando recebido e executa a ação correspondente."""
    if 'pesquisar por' in comando and 'wikipedia' in comando:
        try:
            # Extrai o termo de busca de forma mais segura
            termo = comando.split('pesquisar por ').split(' na wikipedia')
            if termo:
                pesquisar_wikipedia(termo)
            else:
                raise IndexError
        except IndexError:
            falar("Não entendi o que pesquisar. Diga, por exemplo: pesquisar por Albert Einstein na wikipedia.")
    
    elif 'abrir youtube' in comando:
        abrir_youtube()
    
    elif 'farmácia mais próxima' in comando:
        encontrar_farmacia()
    
    else:
        # Retorna False se o comando não foi reconhecido
        return False
        
    # Retorna True se um comando foi executado com sucesso
    return True

def pesquisar_wikipedia(termo):
    """Pesquisa um termo na Wikipedia e fala o resumo."""
    falar(f"Certo, pesquisando por {termo} na Wikipedia.")
    pagina = wiki_wiki.page(termo)
    
    if pagina.exists():
        # Limita o resumo a 3 frases para ser mais direto
        resumo = ". ".join(pagina.summary.split(". ")[0:3]) + "."
        falar(resumo)
    else:
        falar(f"Desculpe, não encontrei uma página para {termo} na Wikipedia.")

def abrir_youtube():
    """Abre o YouTube no navegador padrão."""
    falar("Abrindo o YouTube.")
    webbrowser.open("https://www.youtube.com")

def encontrar_farmacia():
    """Abre o Google Maps com a busca por farmácias próximas."""
    falar("Ok, buscando por farmácias próximas no mapa.")
    webbrowser.open("https://www.google.com/maps/search/farmácia/")