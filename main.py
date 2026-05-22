# main.py
import uuid
import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from graph.graph import build_graph

app = FastAPI(title="Multi-Agent Research Assistant")
graph = build_graph()

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

class QueryRequest(BaseModel):
    query: str

@app.get("/")
def root():
    return FileResponse("static/index.html")

@app.get("/health")
def health():
    return {"status": "ok", "message": "Research Assistant is running!"}

@app.post("/research")
async def run_research(req: QueryRequest):
    config = {"configurable": {"thread_id": str(uuid.uuid4())}}

    initial_state = {
        "query":         req.query,
        "messages":      [],
        "task_queue":    [],
        "findings":      {},
        "citations":     [],
        "synthesis":     "",
        "quality_score": 0.0,
        "gaps":          [],
        "iteration":     0,
        "status":        "running",
        "next_agent":    "",
    }

    async def event_stream():
        async for step in graph.astream(initial_state, config):
            for node_name, output in step.items():
                payload = {
                    "node":          node_name,
                    "next_agent":    output.get("next_agent", ""),
                    "iteration":     output.get("iteration", 0),
                    "quality_score": output.get("quality_score", 0),
                    "status":        output.get("status", "running"),
                    "has_synthesis": bool(output.get("synthesis")),
                }
                yield f"data: {json.dumps(payload)}\n\n"

        # Send final report
        final  = graph.get_state(config)
        values = final.values
        yield f"data: {json.dumps({'node': 'DONE', 'synthesis': values.get('synthesis',''), 'citations': values.get('citations',[])})}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")