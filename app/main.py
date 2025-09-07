from db import MongoDBClient
from crud import create_many, find_many, update_one, delete_one, drop_collection

def seed_data():
    alunos = [
        {"nome": "João", "idade": 18, "nota": 7.5, "turma": "A"},
        {"nome": "Maria", "idade": 19, "nota": 8.2, "turma": "A"},
        {"nome": "Carlos", "idade": 20, "nota": 6.9, "turma": "B"},
    ]
    turmas = [
        {"codigo": "A", "turno": "Manhã"},
        {"codigo": "B", "turno": "Tarde"},
    ]
    cursos = [
        {"nome": "Engenharia", "duracao": "5 anos"},
        {"nome": "Direito", "duracao": "5 anos"},
    ]
    return alunos, turmas, cursos

def main():
    client = MongoDBClient()
    col_alunos = client.get_collection("COLLECTION_ALUNOS")
    col_turmas = client.get_collection("COLLECTION_TURMAS")
    col_cursos = client.get_collection("COLLECTION_CURSOS")

    # Reset
    drop_collection(col_alunos)
    drop_collection(col_turmas)
    drop_collection(col_cursos)

    # Inserir
    alunos, turmas, cursos = seed_data()
    create_many(col_alunos, alunos)
    create_many(col_turmas, turmas)
    create_many(col_cursos, cursos)

    # Ler
    print("Alunos:", find_many(col_alunos))
    print("Turmas:", find_many(col_turmas))
    print("Cursos:", find_many(col_cursos))

    # Update
    update_one(col_alunos, {"nome": "Maria"}, {"$set": {"nota": 9.5}})
    print("Maria após update:", find_many(col_alunos, {"nome": "Maria"}))

    # Delete
    delete_one(col_alunos, {"nome": "Carlos"})
    print("Alunos após delete:", find_many(col_alunos))

    client.close()

if __name__ == "__main__":
    main()
