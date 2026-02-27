from contextlib import asynccontextmanager
from fastapi import Body, FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from db import Base, add_request_data, engine, get_user_requests
from gemini_client import get_answer_from_gemini


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    print("good job!")
    yield
    
app = FastAPI(
    title="проба для Gemini",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500", "http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/requests")
def get_my_requests(request: Request):
    user_ip_addres = request.client.host
    print(f"{user_ip_addres=}")
    user_requests = get_user_requests(ip_addres=user_ip_addres)
    return user_requests


@app.post("/requests")
def send_prompt(
    request: Request,
    prompt:str = Body(embed=True)
):
    user_ip_addres = request.client.host
    answer = get_answer_from_gemini(prompt)
    add_request_data(
        ip_addres=user_ip_addres,
        prompt=prompt,
        response=answer
    )
    return {"answer": answer}
