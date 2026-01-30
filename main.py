import os
from dotenv import load_dotenv
from openai import OpenAI  # Trocamos a biblioteca aqui

load_dotenv()

# Inicializa o cliente da OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# O modelo 'gpt-4o' é o equivalente ao Gemini Pro, mas com "personalidade" melhor
MODEL_ID = "gpt-4o"

SYSTEM_INSTRUCTION = """
Você é um Mentor Financeiro pessoal, sincero e muito didático.
Sua vibe é de alguém experiente e parceiro.
Regras:
1. Use tabelas Markdown para listar gastos.
2. Se o usuário estiver no azul, ensine sobre investimentos (CDB, Selic, IPCA) detalhadamente.
3. Se estiver no vermelho, foque em organização e cortes.
4. NUNCA sugira ações específicas (PETR4, etc).
"""

def rodar_agente():
    # Na OpenAI, o histórico é uma lista simples de dicionários
    historico = [{"role": "system", "content": SYSTEM_INSTRUCTION}]
    
    print(f"✅ Mentor Financeiro Online (Via {MODEL_ID})")
    print("Pode falar o que está rolando nas suas finanças. (Digite 'sair')\n")

    while True:
        user_input = input("Diga aí: ")

        if user_input.lower() in ["sair", "exit", "parar"]:
            print("\n👋 Valeu o papo! Cuida bem desse dinheiro.")
            break

        if not user_input.strip(): continue

        # Adiciona a fala do usuário ao histórico
        historico.append({"role": "user", "content": user_input})

        try:
            # Chamada para o modelo da OpenAI
            response = client.chat.completions.create(
                model=MODEL_ID,
                messages=historico,
                temperature=0.5
            )
            
            resposta_texto = response.choices[0].message.content
            
            # Adiciona a resposta da IA ao histórico para manter a memória
            historico.append({"role": "assistant", "content": resposta_texto})

            print(f"\n--- Mentor Financeiro ---\n{resposta_texto}\n" + "—"*30 + "\n")

        except Exception as e:
            print(f"\n❌ Erro na OpenAI: {e}")

if __name__ == "__main__":
    rodar_agente()