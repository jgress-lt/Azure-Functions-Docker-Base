import azure.functions as func
import azure.durable_functions as df

from azure.durable_functions.decorators.durable_app import DFApp, Blueprint

from Orchestrators.main_orchestrator import main_orchestrator
from Activities.hello_activity import hello_activity
from Triggers.http_start import http_start

app = DFApp(http_auth_level=func.AuthLevel.ANONYMOUS)
bp = Blueprint()

bp.function_name("HttpStart")(
    bp.route(route="orchestrators/start", methods=["GET", "POST"])(
        bp.durable_client_input(client_name="client")(
            http_start
        )
    )
)

bp.function_name("main_orchestrator")(
    bp.orchestration_trigger(context_name="context")(main_orchestrator)
)

bp.function_name("hello_activity")(
    bp.activity_trigger(input_name="name")(hello_activity)
)

app.register_functions(bp)
