import time
from fastapi import APIRouter,HTTPException,status
from fastapi.responses import StreamingResponse
from src.api.schemas import AppRequest
from src.app.rag import graph_agent
from langfuse.langchain import CallbackHandler
from langfuse import get_client,propagate_attributes
from dotenv import load_dotenv

load_dotenv()

langfusehandler = CallbackHandler()
langfuse = get_client()

router = APIRouter(prefix="/chat")

def stream_response(text):

    for word in text.split(" "):
        yield word + " "
        time.sleep(0.02)


@router.post("/")
def invoke_app(request:AppRequest):
    
    with langfuse.start_as_current_observation(
        as_type="span",
        name="invoke-app",
        input=request.query,
    ) as root_span:
        with propagate_attributes(
            session_id=request.sessionid,
            trace_name="rag-app"
        ):
            query = request.query

            try:
                result = graph_agent.invoke(
                    {"query":query},
                    config={"callbacks": [langfusehandler], "run_name": "rag-graph"})

            except Exception as e:
                root_span.update(level='ERROR',status_message=str(e))
                raise HTTPException(
                    status.HTTP_500_INTERNAL_SERVER_ERROR
                )

        response = result["response"]
        root_span.update(output=response)


    return  StreamingResponse(stream_response(response),media_type="text/plain")
