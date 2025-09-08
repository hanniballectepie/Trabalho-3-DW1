# Sistema de Gestão Escolar

Este é um sistema de gestão escolar desenvolvido com FastAPI (backend) e HTML/CSS/JavaScript (frontend).

## Funcionalidades

- Cadastro, edição e exclusão de alunos
- Cadastro de turmas
- Realização de matrículas
- Filtros avançados sem reload
- Exportação de dados em CSV/JSON
- Interface responsiva e acessível

## Estrutura do Projeto

```
/
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── scripts.js
├── backend/
│   ├── app.py
│   ├── models.py
│   ├── database.py
│   ├── seed.py
│   └── requirements.txt
├── README.md
└── REPORT.md
```

## Configuração do Ambiente

1. Instale as dependências do Python:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. Execute o seed para popular o banco de dados:
   ```bash
   python seed.py
   ```

3. Inicie o servidor backend:
   ```bash
   uvicorn app:app --reload
   ```

4. Abra o arquivo `frontend/index.html` em um navegador

## API Endpoints

- `GET /alunos` - Lista todos os alunos
- `POST /alunos` - Cria um novo aluno
- `PUT /alunos/{id}` - Atualiza um aluno
- `DELETE /alunos/{id}` - Remove um aluno
- `GET /turmas` - Lista todas as turmas
- `POST /turmas` - Cria uma nova turma
- `POST /matriculas` - Realiza matrícula de um aluno

## Regras de Negócio

- Não é permitido matricular alunos em turmas que já atingiram sua capacidade máxima
- Ao realizar uma matrícula, o status do aluno é automaticamente alterado para "ativo"

## Peculiaridades Implementadas

1. Filtro avançado sem reload
   - Busca por nome
   - Filtro por turma
   - Filtro por status
   
2. Export CSV/JSON
   - Exportação da lista de alunos em formato CSV
   - Exportação da lista de alunos em formato JSON

3. Acessibilidade
   - Labels ARIA
   - Navegação por teclado
   - Feedback visual para ações
   - Mensagens de status para leitores de tela
