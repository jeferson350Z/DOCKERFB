<<<<<<< HEAD
1-Configuração do MongoDB com Docker
No arquivo docker-compose.yml, eu defini um serviço chamado mongodb.
Usei a imagem oficial mongo:7.
Configurei um usuário root e senha (root / example).
Mapeei a porta 27017 para acesso externo.
Criei um volume chamado mongo_data para persistir os dados do banco mesmo que o container seja reiniciado.

2-Configuração do App Python com Docker
Criei outro serviço chamado app, que é a aplicação Python.
Esse container depende do mongodb e só inicia após o banco estar pronto.
No ambiente (environment), configurei a string de conexão com o Mongo.
Usei o hostname mongodb (nome do serviço no Docker Compose), porque dentro da rede Docker não usamos localhost.
O app roda automaticamente o comando:
python main.py --demo

3-Dockerfile
Criei um Dockerfile simples baseado em python:3.11-slim.
Defini /app como diretório de trabalho.
Copiei as dependências do requirements.txt e instalei com pip.
Depois copiei os arquivos do projeto para dentro da imagem.
O comando padrão (CMD) roda o script principal main.py

4-Dependências
No arquivo requirements.txt, coloquei apenas:
pymongo → para interagir com o MongoDB.
python-dotenv → para carregar variáveis de ambiente do .env.

5-Configuração com Variáveis de Ambiente
Criei um arquivo .env.example para guardar as configurações:
URI de conexão (MONGODB_URI)
Nome do banco (DB_NAME)
Nome das coleções (COLLECTION_ALUNOS, COLLECTION_TURMAS, COLLECTION_CURSOS)
Isso deixa o projeto flexível: se eu quiser mudar o banco ou coleção, basta editar o .env

6-Arquivo db.py
Implementei uma classe MongoDBClient para:
Conectar ao MongoDB usando a URI e nome do banco.
Recuperar coleções pelo nome definido no .env.
Fechar a conexão de forma segura.

7-Arquivo crud.py
Implementei funções genéricas para CRUD:
create_many() → inserir documentos.
find_many() → buscar documentos.
update_one() → atualizar um documento.
delete_one() → excluir um documento.
drop_collection() → apagar uma coleção inteira.
Essas funções são reutilizáveis, podendo ser aplicadas a qualquer coleção (alunos, turmas, cursos).

8-Arquivo main.py
Esse é o coração do projeto.
Criei a função seed_data() que gera dados iniciais:
Alunos (nome, idade, nota, turma).
Turmas (código e turno).
Cursos (nome e duração).
No main() eu faço:
Conecto ao banco com MongoDBClient.
Reseto as coleções (drop_collection).
Insiro dados iniciais (create_many).
Leio os dados (find_many) e mostro no terminal.
Atualizo a nota da Maria (update_one).
Excluo o aluno Carlos (delete_one).
Mostro os resultados finais.
Isso garante que todas as operações de CRUD sejam testadas em sequência.

9-Como rodar
primeiro vamos abrir o terminal e depois digitamos este comando:
docker-compose up --build

Em seguida irav a ontecer isso:
Subir o MongoDB no container mongo_db
Construir a imagem do app Python
Rodar o main.py --demo que:
Cria coleções alunos, turmas, cursos

Insere dados
Lê documentos
Atualiza a Maria
Deleta o Carlos
Mostra os resultados no terminal
=======
# DOCKERFB
>>>>>>> 9274c15463cb5b5c6998574339c15e2c5f141ffc
