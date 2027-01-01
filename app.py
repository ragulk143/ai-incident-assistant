
import os

from dotenv import load_dotenv
from fastapi import FastAPI, Query, HTTPException
from fastapi.responses import Response
from groq import Groq
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

from rag import RAGEngine

load_dotenv()

app = FastAPI(
    title="AI Incident Assistant",
    description="AI-powered Kubernetes troubleshooting assistant",
    version="1.0.0"
)

rag = RAGEngine()

api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key) if api_key else None

rag_errors_total = Counter(
    "rag_errors_total",
    "Total number of failed RAG requests"
)

# Controlled failure switches for demo/testing.
chaos_mode = {
    "index": False,
    "apikey": False
}


@app.on_event("startup")
def startup_event():
    print("Building RAG index...")
    rag.build_index()
    print("AI Incident Assistant is ready!")


@app.get("/")
def home():
    return {
        "message": "AI Incident Assistant is running",
        "docs": "/docs"
    }


@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )


@app.post("/chaos/index")
def chaos_index():
    chaos_mode["index"] = True
    chaos_mode["apikey"] = False

    print("CHAOS: FAISS index failure enabled")

    return {
        "status": "success",
        "message": "Simulated FAISS index failure enabled"
    }


@app.post("/chaos/apikey")
def chaos_apikey():
    chaos_mode["index"] = False
    chaos_mode["apikey"] = True

    print("CHAOS: Groq API key failure enabled")

    return {
        "status": "success",
        "message": "Simulated Groq API key failure enabled"
    }


@app.post("/chaos/reset")
def chaos_reset():
    chaos_mode["index"] = False
    chaos_mode["apikey"] = False

    print("CHAOS: All simulated failures reset")

    return {
        "status": "success",
        "message": "Chaos mode reset. Normal operation restored."
    }


@app.get("/ask")
def ask(q: str = Query(..., min_length=3)):
    try:
        # Simulate a FAISS retrieval failure.
        if chaos_mode["index"]:
            raise RuntimeError(
                "CHAOS_INDEX: Simulated FAISS index failure"
            )

        results = rag.search(q)

        if not results:
            return {
                "question": q,
                "answer": "No matching runbook found.",
                "sources": []
            }

        # Simulate a Groq authentication failure.
        if chaos_mode["apikey"]:
            raise RuntimeError(
                "CHAOS_APIKEY: Simulated Groq authentication failure"
            )

        if client is None:
            raise HTTPException(
                status_code=503,
                detail="Groq API key is not configured."
            )

        context = "\n\n".join(
            f"Source: {item['source']}\n{item['text']}"
            for item in results
        )

        prompt = f"""
You are a DevOps troubleshooting assistant.

Answer the engineer's question using ONLY the runbook
information provided below.

Rules:
1. Do not invent troubleshooting steps.
2. Do not use outside knowledge.
3. If the runbooks do not contain the answer, say so.
4. Never execute commands or claim that you executed commands.
5. Clearly mention the runbook filename used.

Engineer question:
{q}

Retrieved runbooks:
{context}
"""

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2,
            max_tokens=700
        )

        answer = response.choices[0].message.content

        return {
            "question": q,
            "answer": answer,
            "sources": [
                {
                    "file": item["source"],
                    "score": round(item["score"], 4)
                }
                for item in results
            ]
        }

    except HTTPException:
        raise

    except Exception as error:
        rag_errors_total.inc()
        print(f"Request failed: {type(error).__name__}: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to process the question."
        )
