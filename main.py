import uvicorn
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from graph_rag_pipeline import graphrag_pipeline

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="home.html", context={"result": None})

@app.post("/", response_class=HTMLResponse)
async def solution_query(request: Request,
                         query: str = Form(...)):
    solution = graphrag_pipeline(query)
    return templates.TemplateResponse(request=request, name='home.html', context={'result': solution})

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)