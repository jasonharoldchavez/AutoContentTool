# AutoContentTool interface

The HTML, CSS, and JavaScript interface is served by the FastAPI application at `/`. Static assets are served from `/static`.

The interface calls the same-origin `POST /generate` endpoint. No separate frontend deployment or API URL configuration is required.

This MVP performs deterministic text cleanup and extraction only. It does not call an AI model.
