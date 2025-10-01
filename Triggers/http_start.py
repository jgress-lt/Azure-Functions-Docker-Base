import azure.functions as func
import azure.durable_functions as df

async def http_start(req: func.HttpRequest, client: df.DurableOrchestrationClient):
    """HTTP trigger that starts a durable orchestration."""
    name = req.params.get("name", "Functions")
    instance_id = await client.start_new("main_orchestrator", None, name)
    return client.create_check_status_response(req, instance_id)