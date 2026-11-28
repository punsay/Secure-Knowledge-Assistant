"""HTTP interfaces for Secure Knowledge Assistant."""


from starlette.concurrency import run_in_threadpool
from starlette.requests import Request
from starlette.responses import JSONResponse

from .audit import audited_call
from .mcp_server import create_server
from .workflow import run_workflow


def unauthorized():
    return JSONResponse({"error": "Invalid API key"}, status_code=401)


class MCPAuthentication:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http" and scope["path"] == "/mcp":
            key = Request(scope).headers.get("x-api-key")
            try:
                with audited_call(key, "mcp_access"):
                    pass
            except PermissionError:
                await unauthorized()(scope, receive, send)
                return
        await self.app(scope, receive, send)


async def ask(request):
    key = request.headers.get("x-api-key")
    try:
        with audited_call(key, "ask"):
            try:
                body = await request.json()
            except (ValueError, UnicodeError):
                body = None
            question = body.get("question") if isinstance(body, dict) else None
            if not isinstance(question, str) or not question.strip():
                raise InvalidQuestion
            result = await run_in_threadpool(run_workflow, key, question)
            return JSONResponse({"answer": result["answer"], "citations": result["citations"]})
    except PermissionError:
        return unauthorized()
    except InvalidQuestion:
        return JSONResponse({"error": "Provide a nonempty question"}, status_code=400)
    except Exception:
        return JSONResponse({"error": "Policy service unavailable"}, status_code=503)


class InvalidQuestion(ValueError):
    pass


def create_app():
    server = create_server(http=True)
    server.custom_route("/ask", methods=["POST"])(ask)
    app = server.streamable_http_app()
    app.add_middleware(MCPAuthentication)
    return app
