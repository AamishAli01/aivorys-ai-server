#!/bin/bash
source ai_env/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8000