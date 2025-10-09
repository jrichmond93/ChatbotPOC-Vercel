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

def handler(request):
    """Vercel serverless function handler"""
    
    # Handle CORS preflight
    if request.method == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'POST, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type'
            },
            'body': ''
        }
    
    # Only handle POST requests
    if request.method != 'POST':
        return {
            'statusCode': 405,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({'error': 'Method not allowed'})
        }
    
    try:
        # Parse request body
        if hasattr(request, 'get_json'):
            body = request.get_json() or {}
        else:
            # Fallback for different request formats
            body_str = getattr(request, 'data', b'').decode('utf-8')
            if not body_str and hasattr(request, 'body'):
                body_str = request.body
            body = json.loads(body_str) if body_str else {}
            
        message = body.get('message', '')
        session_id = body.get('sessionId') or str(uuid.uuid4())
        request_context = body.get('context', {})
        
        if not message:
            return {
                'statusCode': 400,
                'headers': {
                    'Access-Control-Allow-Origin': '*',
                    'Content-Type': 'application/json'
                },
                'body': json.dumps({'error': 'Message is required'})
            }
        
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
        response_data = {
            'response': bot_message,
            'sessionId': session_id,
            'conversationSummary': f"Chat with {len(messages)} messages"
        }
        
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json'
            },
            'body': json.dumps(response_data)
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({'error': str(e)})
        }