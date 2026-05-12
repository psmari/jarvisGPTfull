# SENAI GPT - Chat Application

Uma aplicação de chat que utiliza a API do OpenAI para fornecer respostas inteligentes através do assistente Jarvis.

## Estrutura do Projeto

```
SENAI_Jarvis_GPT_Turma_2/
├── app.py                 # Backend Flask
├── requirements.txt       # Dependências Python
├── .env                  # Variáveis de ambiente (API keys)
├── index.html            # Frontend HTML
├── index.js              # Frontend JavaScript
├── style.css             # Estilos CSS
├── keys.json             # (Não usado mais - substituído pelo backend)
└── img/                  # Imagens do projeto
```

## Configuração e Instalação

### 1. Configurar o Backend Python

1. **Instalar Python** (versão 3.8 ou superior)

2. **Instalar as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configurar as variáveis de ambiente:**
   - O arquivo `.env` já contém as chaves necessárias
   - Certifique-se de que a chave da OpenAI está válida

### 2. Executar o Backend

```bash
python app.py
```

O backend será executado em: `http://localhost:5000`

### 3. Executar o Frontend

1. **Abrir o arquivo HTML:**
   - Abra o arquivo `index.html` em um navegador web
   - Ou use um servidor local como Live Server (VS Code extension)

2. **Usar um servidor local (recomendado):**
   ```bash
   # Se você tem Python instalado
   python -m http.server 8000
   
   # Ou se você tem Node.js
   npx serve .
   ```

## Como Usar

1. **Iniciar o backend:** Execute `python app.py`
2. **Abrir o frontend:** Abra `index.html` no navegador
3. **Conversar:** Digite sua pergunta no campo de texto e pressione Enter ou clique no botão enviar
4. **Histórico:** Todas as conversas ficam salvas no histórico acima do campo de entrada

## Funcionalidades

- ✅ Chat em tempo real com IA
- ✅ Histórico de conversas
- ✅ Modo escuro/claro
- ✅ Interface responsiva
- ✅ Backend seguro com variáveis de ambiente
- ✅ Tratamento de erros
- ✅ Feedback visual durante processamento

## API Endpoints

### Backend (Flask)

- `GET /` - Informações da API
- `POST /chat` - Enviar mensagem para a IA
- `GET /health` - Status do servidor

### Exemplo de uso da API:

```javascript
// Enviar mensagem
fetch('http://localhost:5000/chat', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({
        message: "Olá, como você está?"
    })
})
.then(response => response.json())
.then(data => console.log(data.response));
```

## Tecnologias Utilizadas

### Backend
- **Python 3.8+**
- **Flask** - Framework web
- **Flask-CORS** - Suporte a CORS
- **OpenAI** - API de IA
- **python-dotenv** - Gerenciamento de variáveis de ambiente

### Frontend
- **HTML5**
- **CSS3** (com suporte a modo escuro)
- **JavaScript ES6+**
- **Font Awesome** - Ícones

## Estrutura de Arquivos de Configuração

### .env
```
OPENAI_API_KEY=sua_chave_aqui
MICROSOFT_API_KEY=chave_microsoft_se_necessario
FLASK_ENV=development
FLASK_DEBUG=True
```

### requirements.txt
```
Flask==2.3.3
Flask-CORS==4.0.0
openai==0.28.1
python-dotenv==1.0.0
```

## Solução de Problemas

### Erro de CORS
- Certifique-se de que o Flask-CORS está instalado
- Verifique se o backend está rodando na porta 5000

### Erro de API Key
- Verifique se a chave da OpenAI no arquivo `.env` está correta
- Certifique-se de que a chave tem créditos disponíveis

### Frontend não conecta ao backend
- Verifique se o backend está rodando em `http://localhost:5000`
- Confirme que não há firewall bloqueando a porta 5000

## Desenvolvimento

Para contribuir com o projeto:

1. Clone o repositório
2. Configure o ambiente virtual Python
3. Instale as dependências
4. Execute os testes
5. Faça suas alterações
6. Envie um pull request

## Licença

Este projeto é para fins educacionais do SENAI.