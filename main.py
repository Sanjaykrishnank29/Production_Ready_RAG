import inngest
import logging
import uuid
import os
import datetime

from fastapi import FastAPI
from dotenv import load_dotenv

import inngest
import inngest.fast_api

from inngest.experimental import ai

load_dotenv()

inngest_client = inngest.Inngest(
    app_id="rag_app",
    logger=logging.getLogger("uvicorn"),
    is_production=False,
    serializer=inngest.PydanticSerializer(),
)


app = FastAPI()

inngest.fast_api.serve(
    app,
    inngest_client,
    functions=[]
)