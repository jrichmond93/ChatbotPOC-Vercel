import json
import random

def handler(event, context):
    """Vercel serverless function handler for suggestions API"""
    
    # Handle CORS preflight
    if event.get('httpMethod') == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'POST, OPTIONS'
            },
            'body': ''
        }
    
    # Only accept POST requests
    if event.get('httpMethod') != 'POST':
        return {
            'statusCode': 405,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({'error': 'Method not allowed'})
        }
    
    headers = {
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Headers': 'Content-Type',
        'Access-Control-Allow-Methods': 'POST, OPTIONS',
        'Content-Type': 'application/json'
    }
    
    try:
        # Parse request body
        body = json.loads(event.get('body', '{}'))
        is_follow_up = body.get('isFollowUp', False)
        request_context = body.get('context', {})
        
        # Suggestion pools
        initial_suggestions = [
            "Tell me about the stock market",
            "What's your favorite stock?",
            "How do I start investing?",
            "Explain market volatility",
            "What are blue chip stocks?"
        ]
        
        follow_up_suggestions = [
            "Tell me more about that",
            "What else should I know?",
            "Any investment tips?",
            "How does that affect prices?",
            "What about risk management?"
        ]
        
        stock_context = request_context.get('stock', {})
        stock_symbol = stock_context.get('symbol', 'this stock') if isinstance(stock_context, dict) else 'this stock'
        
        stock_suggestions = [
            f"What's driving {stock_symbol}'s performance?",
            f"Should I invest in {stock_symbol}?",
            f"What are {stock_symbol}'s competitors?",
            "What's the company's outlook?",
            "How volatile is this stock?"
        ]
        
        # Choose appropriate suggestion pool
        if request_context.get('page') == 'stocks' and stock_context:
            suggestions_pool = stock_suggestions
        elif is_follow_up:
            suggestions_pool = follow_up_suggestions
        else:
            suggestions_pool = initial_suggestions
        
        # Return 3 random suggestions
        selected_suggestions = random.sample(suggestions_pool, min(3, len(suggestions_pool)))
        
        response = {'suggestions': selected_suggestions}
        
        return {
            'statusCode': 200,
            'headers': headers,
            'body': json.dumps(response)
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': headers,
            'body': json.dumps({'error': str(e)})
        }