"""Il chatbot del corso: una classe sola, da costruire nei tre lab.

Costruisci UN solo oggetto `Chatbot` e fallo crescere a strati. Cosa serve in ogni
lab è spiegato sulle slide e in CONSEGNA.md — qui ci sono solo le firme da riempire.

Verifica:    python check_lab1.py  /  check_lab2.py  /  check_lab3.py   (senza chiave)
Prova reale: python chatbot.py   (serve il .env con la chiave)
"""
from llm_client import LLMClient
from dotenv import load_dotenv

load_dotenv()


class Chatbot:
    def __init__(self, nome="Aiko", tono="cordiale e conciso"):
        self.client = LLMClient()
        self.nome=nome
        self.istruzioni = (
            f"Sei {nome}, un assistente {tono}. "
            "Rispondi sempre in italiano. "
            "Se non conosci la risposta, dillo invece di inventare."
        )
        self.storia = []

    def send(self, testo):
        self.storia.append({"role":"user", "content":testo})
        risposta=self.client.chat(self.storia,instructions=self.istruzioni)
        self.storia.append({"role":"assistant","content":risposta})
        return risposta

    def chat(self):
        print(f"Ciao, sono {self.nome}. Fammi una domanda, scrivi 'esci' per uscire.")
        while True:
            text = input("Utente: ")
            if text =="esci":
                break
            risposta = self.send(text)
            print(f"{self.nome}: {risposta}", end="", flush=True)
            print()


if __name__ == "__main__":
    Chatbot().chat()
