from http.server import BaseHTTPRequestHandler
import json
import uuid
from datetime import datetime

# Global conversation memory (simplified for serverless)
conversations = {}

def get_conversation_history(session_id):
    return conversations.get(session_id, {
        'messages': [],
        'personal_info': {},
        'conversation_summary': '',
        'context': {}
    })

def update_conversation(session_id, messages, personal_info=None, context=None):
    if session_id not in conversations:
        conversations[session_id] = {
            'messages': [],
            'personal_info': {},
            'conversation_summary': '',
            'context': {}
        }
    
    conversations[session_id]['messages'] = messages
    if personal_info:
        conversations[session_id]['personal_info'].update(personal_info)
    if context:
        conversations[session_id]['context'].update(context)

def generate_response(message, conversation, context):
    """Generate bot response based on message and context"""
    message_lower = message.lower()
    
    if any(word in message_lower for word in ['hello', 'hi', 'hey']):
        return "Hello! How can I help you today?"
    elif 'stock' in message_lower or context.get('page') == 'stocks':
        stock_info = context.get('stock', {})
        if stock_info:
            return f"I see you're asking about {stock_info.get('symbol', 'this stock')}! Current price is ${stock_info.get('price', 'N/A')}. What would you like to know?"
        return "I can help you with stock information! What specific stock are you interested in?"
    elif any(word in message_lower for word in ['help', 'support']):
        return "I'm here to help! You can ask me about stocks, general information, or just chat."
    elif 'price' in message_lower:
        return "I can help you with stock prices! Which stock are you interested in?"
    else:
        return f"That's interesting! Tell me more about '{message[:30]}{'...' if len(message) > 30 else ''}"

def extract_personal_info(message):
    """Extract personal information from message"""
    words = message.split()
    personal_info = {}
    
    # Look for "I'm" or "I am" followed by a name
    for i, word in enumerate(words):
        if word.lower() in ['im', "i'm", 'i', 'am'] and i + 1 < len(words):
            next_word = words[i + 1]
            if next_word.isalpha() and next_word[0].isupper():
                personal_info['name'] = next_word
                break
    
    return personal_info

class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_POST(self):
        try:
            # Get request body
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length > 0:
                post_data = self.rfile.read(content_length)
                body = json.loads(post_data.decode('utf-8'))
            else:
                body = {}
                
            message = body.get('message', '')
            session_id = body.get('sessionId') or str(uuid.uuid4())
            request_context = body.get('context', {})
            
            if not message:
                self.send_response(400)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps({'error': 'Message is required'}).encode('utf-8'))
                return
            
            # Get conversation history
            conversation = get_conversation_history(session_id)
            messages = conversation['messages']
            
            # Add user message to history
            messages.append({
                'sender': 'user',
                'message': message,
                'timestamp': datetime.now().isoformat()
            })
            
            # Generate bot response
            bot_message = generate_response(message, conversation, request_context)
            
            # Add bot response to history
            messages.append({
                'sender': 'bot',
                'message': bot_message,
                'timestamp': datetime.now().isoformat()
            })
            
            # Extract personal info
            personal_info = extract_personal_info(message)
            
            # Update conversation memory
            update_conversation(session_id, messages, personal_info, request_context)
            
            # Send response
            response = {
                'response': bot_message,
                'sessionId': session_id,
                'conversationSummary': f"Chat with {len(messages)} messages"
            }
            
            # Set response headers
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            
            # Send response body
            self.wfile.write(json.dumps(response).encode('utf-8'))
            
        except Exception as e:
            # Error response
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps({'error': str(e)}).encode('utf-8'))