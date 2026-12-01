# API Contract: Inscrições

**Base URL**: `/api/inscricoes`

## Endpoints

### 1. Listar Inscrições
- **Method**: `GET`
- **Path**: `/`
- **Response**: `200 OK`
  ```json
  [
    {
      "id": 1,
      "nome": "João Silva",
      "email": "joao@exemplo.com",
      "trilha": "Web"
    }
  ]
  ```

### 2. Buscar Inscrição por ID
- **Method**: `GET`
- **Path**: `/{id}`
- **Response**: `200 OK` ou `404 Not Found`

### 3. Criar Inscrição
- **Method**: `POST`
- **Path**: `/`
- **Body**:
  ```json
  {
    "nome": "Maria Souza",
    "email": "maria@exemplo.com",
    "trilha": "Mobile"
  }
  ```
- **Response**: 
  - `201 Created`: Sucesso.
  - `409 Conflict`: E-mail já cadastrado.
  - `422 Unprocessable Entity`: Dados inválidos (ex: trilha inexistente, campos vazios).

### 4. Atualizar Inscrição
- **Method**: `PUT`
- **Path**: `/{id}`
- **Body**: Mesma estrutura da criação.
- **Response**:
  - `200 OK`: Sucesso.
  - `404 Not Found`: Inscrição não encontrada.
  - `409 Conflict`: E-mail já cadastrado por outro participante.
  - `422 Unprocessable Entity`: Dados inválidos.

### 5. Excluir Inscrição
- **Method**: `DELETE`
- **Path**: `/{id}`
- **Response**: `204 No Content` ou `404 Not Found`
