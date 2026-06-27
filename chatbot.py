"""Il chatbot del corso: una classe sola, da costruire nei tre lab.

Costruisci UN solo oggetto `Chatbot` e fallo crescere a strati. Cosa serve in ogni
lab è spiegato sulle slide e in CONSEGNA.md — qui ci sono solo le firme da riempire.

Verifica:    python check_lab1.py  /  check_lab2.py  /  check_lab3.py   (senza chiave)
Prova reale: python chatbot.py   (serve il .env con la chiave)
"""
from llm_client import LLMClient
from dotenv import load_dotenv
import tiktoken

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
        self.token_budget = 200
 
    def send(self, testo):
        self.storia.append({"role":"user", "content":testo})

        # elaborazione risposta
        usage,risposta=self.client.chat(self.storia,instructions=self.istruzioni)
        self.storia.append({"role":"assistant","content":risposta})
        print("*********************************** storia",self.storia)

        # logica conteggio token
        enc = tiktoken.get_encoding("o200k_base")
        input_token=len(enc.encode(testo))
        print(f"######################### token input: {usage.input_tokens}")
        print(f"######################### token output: {usage.output_tokens}")
        print(f"######################### token totali: {usage.total_tokens}")
        print(f"######################### token messaggio: {input_token}")
        print(f"######################### token totali prossima richiesta: {usage.input_tokens + usage.output_tokens +input_token}")
        if(usage.input_tokens + usage.output_tokens +input_token > self.token_budget):
            self.storia=self.storia[2:]
            print("*********************************** storia accorciata",self.storia)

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
