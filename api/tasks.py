import json

def handler(event, context):
    """
    Simple tasks API endpoint for Vercel serverless functions
    Returns mock task data for demo purposes
    """
    
    # Handle CORS preflight
    if event.get('httpMethod') == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS'
            },
            'body': ''
        }
    
    method = event.get('httpMethod', 'GET')
    
    # Mock task data
    mock_tasks = [
        {"id": 1, "title": "Learn React and Python integration", "completed": False},
        {"id": 2, "title": "Deploy to Vercel successfully", "completed": True},
        {"id": 3, "title": "Test ChatBot functionality", "completed": False}
    ]
    
    headers = {
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Headers': 'Content-Type',
        'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS',
        'Content-Type': 'application/json'
    }
    
    try:
        if method == 'GET':
            # Return all tasks
            return {
                'statusCode': 200,
                'headers': headers,
                'body': json.dumps(mock_tasks)
            }
        
        elif method == 'POST':
            # Create new task
            body = json.loads(event.get('body', '{}'))
            new_task = {
                'id': len(mock_tasks) + 1,
                'title': body.get('title', 'New Task'),
                'completed': False
            }
            mock_tasks.append(new_task)
            
            return {
                'statusCode': 201,
                'headers': headers,
                'body': json.dumps(new_task)
            }
        
        else:
            return {
                'statusCode': 405,
                'headers': headers,
                'body': json.dumps({'error': 'Method not allowed'})
            }
            
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': headers,
            'body': json.dumps({'error': str(e)})
        }