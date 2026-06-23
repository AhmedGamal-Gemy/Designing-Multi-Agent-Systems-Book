from picoagents.webui import serve

from main import orchestrator


serve(entities=[orchestrator], port=8070, auto_open=True)

