// Speech recognition removed - text-only messaging

// Backend API configuration
const API_BASE_URL = 'http://localhost:5000';

document.addEventListener('DOMContentLoaded', function () {
    const toggleButton = document.getElementById('toggle-mode');    
    toggleButton.addEventListener('click', function () {
        TrocarTema();
    });
});

const TrocarTema = () => {

    const body = document.body;
    const isDarkMode = body.classList.contains('dark-mode');

    body.classList.toggle('dark-mode');    

    const toggleButton = document.getElementById('toggle-mode');
    toggleButton.innerHTML = isDarkMode ? '<i class="fas fa-sun"></i>' : '<i class="fas fa-moon"></i>';
}

// Método para consultar o backend
const ConsultarOpenAI = (pergunta) => {
    // Mostrar que está processando como texto simples
    MostrarProcessando();

    // Configurar o cabeçalho da requisição
    const headers = {
        'Content-Type': 'application/json',
    };

    // Configurar o corpo da requisição
    const body = JSON.stringify({
        message: pergunta,
        previous_response_id: previousResponseId
    });

    // Configurar as opções da requisição
    const requestOptions = {
        method: 'POST',
        headers: headers,
        body: body
    };

    // Fazer a requisição para o backend
    fetch(`${API_BASE_URL}/chat`, requestOptions)
    .then(response => {
        if (!response.ok) {
            return response.json().then(errorData => {
                throw new Error(errorData.error || `Erro HTTP: ${response.status}`);
            });
        }
        return response.json();
    })
    .then(result => {
        if (result.response) {
            previousResponseId = result.response_id;
            ExibirResposta(result.response);
        } else {
            ExibirResposta("Erro: Resposta inválida do servidor.");
        }
    })
    .catch(error => {
        console.error('Erro:', error);
        ExibirResposta(`Erro ao consultar o servidor: ${error.message}`);
    });
}

// Voice capture functionality removed - using text input only


// Array para armazenar o histórico da conversa
let conversationHistory = [];
let processingElement = null;
let previousResponseId = null;

const AdicionarMensagem = (tipo, conteudo) => {
    const chatHistory = document.getElementById('chat-history');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${tipo}-message`;
    
    const timestamp = new Date().toLocaleTimeString('pt-BR', {
        hour: '2-digit',
        minute: '2-digit'
    });
    
    messageDiv.innerHTML = `
        <div class="message-header">${tipo === 'user' ? 'Você' : 'Jarvis'} - ${timestamp}</div>
        <div class="message-content">${conteudo}</div>
    `;
    
    chatHistory.appendChild(messageDiv);
    
    // Scroll para a última mensagem
    chatHistory.scrollTop = chatHistory.scrollHeight;
    
    // Adicionar ao histórico
    conversationHistory.push({
        tipo: tipo,
        conteudo: conteudo,
        timestamp: new Date()
    });
}

const MostrarProcessando = () => {
    const chatHistory = document.getElementById('chat-history');
    processingElement = document.createElement('div');
    processingElement.className = 'processing-text';
    processingElement.textContent = 'Processando sua pergunta...';
    
    chatHistory.appendChild(processingElement);
    chatHistory.scrollTop = chatHistory.scrollHeight;
}

const RemoverProcessando = () => {
    if (processingElement) {
        processingElement.remove();
        processingElement = null;
    }
}

const ExibirResposta = (resposta) => {
    RemoverProcessando();
    AdicionarMensagem('bot', resposta);
}


// Initialize text-only messaging
document.addEventListener('DOMContentLoaded', function() {
    const captureButton = document.getElementById('capture');
    const promptInput = document.getElementById('prompt');
    
    captureButton.addEventListener('click', function() {
        const pergunta = promptInput.value.trim();
        if (pergunta) {
            // Adicionar mensagem do usuário ao histórico
            AdicionarMensagem('user', pergunta);
            ConsultarOpenAI(pergunta);
            promptInput.value = '';
        }
    });
    
    promptInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            const pergunta = promptInput.value.trim();
            if (pergunta) {
                // Adicionar mensagem do usuário ao histórico
                AdicionarMensagem('user', pergunta);
                ConsultarOpenAI(pergunta);
                promptInput.value = '';
            }
        }
    });
});