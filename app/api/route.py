from fastapi import APIRouter, Query, Path, HTTPException
from typing import Dict, Any
import asyncio

router = APIRouter(prefix="/test", tags=["API"])
    
@router.get("/hello") # just return (Heello, I am from RENDER) for testing. don't take any parameters
async def hello() -> Dict[str, Any]:
    """
    A simple endpoint to greet the user.
    """
    await asyncio.sleep(0.1)  # Simulate some async work
    return {"message": f"Hello, I am from RENDER!"}