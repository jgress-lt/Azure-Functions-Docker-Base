import azure.durable_functions as df

def main_orchestrator(context: df.DurableOrchestrationContext):
    """Main orchestrator function that coordinates activities."""
    # Get input from the HTTP starter
    name = context.get_input() or "Functions"
    
    # Call the activity function
    result = yield context.call_activity("hello_activity", name)
    return result