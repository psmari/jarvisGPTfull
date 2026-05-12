from flask import Flask, request, jsonify
from flask_cors import CORS
import openai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure OpenAI
openai.api_key = os.getenv('OPENAI_API_KEY')

@app.route('/')
def home():
    return jsonify({
        "message": "SENAI GPT Backend API",
        "status": "running",
        "endpoints": {
            "/chat": "POST - Send message to AI"
        }
    })

@app.route('/chat', methods=['POST'])
def chat():
    try:
        # Get the message from request
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({
                "error": "Message is required"
            }), 400
        
        user_message = data['message']
        
        if not user_message.strip():
            return jsonify({
                "error": "Message cannot be empty"
            }), 400
        
        # Call OpenAI API
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "Jarvis é um chatbot pontual e muito simpático que ajuda as pessoas"
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            temperature=0.2,
            max_tokens=500
        )
        
        # Extract the AI response
        ai_response = response.choices[0].message.content
        
        return jsonify({
            "response": ai_response,
            "status": "success"
        })
        
    except openai.error.AuthenticationError:
        return jsonify({
            "error": "Erro de autenticação com a API OpenAI"
        }), 401
        
    except openai.error.RateLimitError:
        return jsonify({
            "error": "Limite de requisições excedido. Tente novamente em alguns minutos."
        }), 429
        
    except openai.error.APIError as e:
        return jsonify({
            "error": f"Erro na API OpenAI: {str(e)}"
        }), 500
        
    except Exception as e:
        return jsonify({
            "error": f"Erro interno do servidor: {str(e)}"
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "SENAI GPT Backend"
    })

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    print(f"Starting SENAI GPT Backend on port {port}")
    print(f"Debug mode: {debug}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)