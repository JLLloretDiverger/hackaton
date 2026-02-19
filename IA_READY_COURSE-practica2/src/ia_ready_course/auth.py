import os
from fastapi import Header, HTTPException
from dotenv import load_dotenv

load_dotenv()

VALID_API_KEYS = os.getenv('API_KEYS', '')

async def verify_api_key(x_api_key: str = Header(...)):
    if not x_api_key:
        raise HTTPException(
            status_code=401,
            detail={
                'error': 'API key is missing',
                'message': 'Please provide an API key in X-API-Key header'
            }
        )
    
    if x_api_key not in VALID_API_KEYS:
        raise HTTPException(
            status_code=403,
            detail={
                'error': 'Invalid API key',
                'message': 'The provided API key is not valid'
            }
        )
    
    return x_api_key