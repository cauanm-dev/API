from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title= "API de Clientes",
    description= "Sistema para gerenciamento e consulta de clientes"
)

clientes_db = [
    {"id": 1, "nome": "Carlos Eduardo", "email": "carlos@email.com"},
    {"id": 2, "nome": "Ana Paula", "email": "ana@email.com"}
]

class Cliente(BaseModel):
    nome: str
    email: str

@app.get("/")
def rota_principal():
    return {
        "status": "sucesso",
        "mensagem": "API de Clientes operando normalmente."
    }

@app.get("/clientes")
def listar_clientes():
    return clientes_db

@app.post("/clientes")
def cadastrar_cliente(novo_cliente: Cliente):
    novo_id = len(clientes_db) + 1

    cliente_formatado = {
        "id": novo_id,
        "nome": novo_cliente.nome,
        "email": novo_cliente.email
    }

    clientes_db.append(cliente_formatado)
    
    return {
        "status": "sucesso", 
        "mensagem": f"Cliente {novo_cliente.nome} cadastrado com sucesso!"
    }
    