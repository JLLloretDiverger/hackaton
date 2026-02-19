from typing import Annotated
from datetime import datetime
import asyncio
from sqlalchemy.orm import Session
from fastapi import FastAPI, Depends, HTTPException
from .auth import verify_api_key
from .models.question import QuestionRequest, Question
from .database.sqlalchemy import get_db, engine, Base

app = FastAPI(
    title="HR Copilot API",
    description="API del Copiloto de RRHH",
    version="0.1.0"
)

# Base.metadata.drop_all(bind=engine)

Base.metadata.create_all(bind=engine)

db_dependency = Annotated[Session, Depends(get_db)]

MAX_CONCURRENT_REQUESTS = 3
request_semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)     


@app.get("/")
async def root():
    """Endpoint raíz"""
    return {"message": "HR Copilot API - Use /ask endpoint"}

@app.post("/ask")
async def ask(
    question_request: QuestionRequest, 
    db: db_dependency,
    api_key: str = Depends(verify_api_key)
):
    """
    Requiere autenticación mediante X-API-Key header
    """
    # Control de concurrencia
    async with request_semaphore:
        print(f"🔄 Procesando: {question_request.question[:50]}...")
        start_time = datetime.now()
        
        if not question_request.question.strip():
            raise HTTPException(
                status_code=400,
                detail="La pregunta no puede estar vacía"
            )
        
        # 🐌 MOCK: Simular LLM lento (comentar/descomentar para activar)
        await asyncio.sleep(10)  # Simula 10 segundos de procesamiento del LLM
        
        # Simulación de tokens usados
        tokens_used = db.query(Question.tokens_used).count() + 1  
        
        if tokens_used > 10:
            raise HTTPException(
                status_code=403,
                detail="Límite de tokens alcanzado. No se pueden hacer más preguntas."
            )
        
        # Calcular tiempo de ejecución
        execution_time = (datetime.now() - start_time).total_seconds() * 1000
        
        db_question = Question(
            timestamp=datetime.now(),
            api_key=api_key,
            question=question_request.question,
            response="Soy el Copiloto de RRHH, pronto podré ayudarte.",
            tokens_used=tokens_used,
            execution_time_ms=execution_time
        )
        db.add(db_question)
        db.commit()
        db.refresh(db_question)
        
        print(f"✅ Completado en {execution_time:.0f}ms")
        
        return {"response": "Soy el Copiloto de RRHH, pronto podré ayudarte.",
                "tokens_used": f"Se han utilizado: {tokens_used} tokens. "
                "Cuando se alcance el límite de 10 tokens, no se podrá hacer más preguntas.",
                "execution_time_ms": execution_time} 

@app.get("/questions")
async def get_questions(
    db: db_dependency,
    api_key: str = Depends(verify_api_key)
):
    """
    Obtener todas las preguntas realizadas con el API key proporcionado.
    Requiere autenticación mediante X-API-Key header
    """
    questions = db.query(Question).filter(Question.api_key == api_key).all()
    questions_list = []

    for question in questions:
        questions_list.append({
            question.question
        })
        

    return {"questions_done": questions_list,
            "tokens_used": f"Se han utilizado: {len(questions_list)} tokens."}
