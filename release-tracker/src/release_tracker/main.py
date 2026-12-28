from fastapi import FastAPI

app = FastAPI(
    title="Release Tracker",
    description="API for tracking software releases",
    version="1.0.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    """
    Health check endpoint to verify that the API is running.
    Returns a simple JSON response indicating the status of the API.
    """
    return {"status": "ok"}


@app.get("/projects")
def list_projects() -> dict[str, list[str]]:
    """
    Endpoint to list all tracked projects.
    Returns a JSON response containing a list of project names.
    """
    # Placeholder for actual project retrieval logic
    projects = ["Project A", "Project B", "Project C"]
    return {"projects": projects}
