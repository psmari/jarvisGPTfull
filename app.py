from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Configure OpenAI client
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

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
    
        previous_response_id = data.get('previous_response_id')

        # Call OpenAI Responses API
        params = {
            "prompt": {
                "id": "pmpt_6a0ca83d1b1c8195be5020dd46fdac54016ab19b2fd401ad",
                "version": "1"
            },
            "input": user_message
        }

        if previous_response_id:
            params["previous_response_id"] = previous_response_id

        response = client.responses.create(**params)

        # Extract the AI response
        ai_response = response.output_text

        return jsonify({
            "response": ai_response,
            "response_id": response.id,
            "status": "success"
        })
        
    except Exception as openai_error:
        # Handle OpenAI specific errors
        if "authentication" in str(openai_error).lower():
            return jsonify({
                "error": "Erro de autenticação com a API OpenAI"
            }), 401
        elif "rate limit" in str(openai_error).lower():
            return jsonify({
                "error": "Limite de requisições excedido. Tente novamente em alguns minutos."
            }), 429
        elif "api" in str(openai_error).lower():
            return jsonify({
                "error": f"Erro na API OpenAI: {str(openai_error)}"
            }), 500
        else:
            # Re-raise if it's not an OpenAI error
            raise openai_error
        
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