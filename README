📚 API de Gestão Acadêmica com FastAPI & PostgreSQL
Este projeto é uma API REST desenvolvida para gerenciar o ecossistema de uma instituição de ensino, abrangendo desde a modelagem de entidades (estudantes, professores e disciplinas) até a persistência de dados em um banco robusto. 

🚀 Sobre o Projeto
O objetivo principal foi transformar uma modelagem conceitual de banco de dados em uma aplicação funcional. O sistema gerencia as relações entre:
        Estudantes: Cadastro de alunos com informações de endereço.
        Professores: Gestão do corpo docente.
        Disciplinas: Organização das matérias oferecidas.
        Matrículas: A inteligência por trás da relação entre alunos, professores e disciplinas.

🎨 Interface e Experiência do Usuário
Diferente de APIs que retornam apenas JSON, este projeto conta com:
    Página de Boas-Vindas: A rota raiz (/) entrega uma página estilizada em HTML/CSS, proporcionando uma recepção amigável e links diretos para a documentação.
    Documentação Interativa: Integração nativa com Swagger UI para testes em tempo real.

🛠️ Tecnologias Utilizadas
        Python 3.14
        FastAPI: Framework moderno e de alta performance para construção de APIs.
        PostgreSQL: Banco de dados relacional de nível empresarial.
        SQLAlchemy: ORM para mapeamento das entidades e interações com o banco.
        Pydantic: Para validação de dados e schemas. 

📂 Estrutura do Projeto
        database.py: Configuração da conexão com o PostgreSQL e sessão do banco.
        models.py: Definição das tabelas e relacionamentos (ORM).
        schemas.py: Modelos de validação de dados (Pydantic) para entrada e saída da API.
        main.py: O coração da aplicação, contendo todas as rotas e a lógica de execução. 
        
🔧 Como Executar
    1- Clone o repositório:
        git clone https://github.com
        cd seu-repositorio

    2- Crie um ambiente virtual e instale as dependências:
        python -m venv venv
        source venv/bin/activate  # No Windows: venv\Scripts\activate
        pip install -r requirements.txt


    3- Configure o Banco de Dados:
        Certifique-se de que o PostgreSQL está rodando localmente e atualize a string de conexão no arquivo database.py.

    4- Inicie o servidor:
        uvicorn main:app --reload


    5- Acesse a aplicação:
        Home (HTML): 127.0.0
        Swagger UI: 127.0.0

🧠 Aprendizados
    Durante o desenvolvimento, exploramos:
        Modelagem de dados relacional.
        Implementação de relacionamentos (Um-para-Muitos e Muitos-para-Muitos).
        Vantagens de utilizar o PostgreSQL em ambientes que exigem consistência e escalabilidade.

Desenvolvido por Luiz Bocaiuva 👋
