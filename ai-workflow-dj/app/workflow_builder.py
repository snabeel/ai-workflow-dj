import json

def build_workflow(parsed_json):
    """Convert parsed command into a formatted automation workflow."""
    workflow = {
        "type": "automation",
        "trigger": parsed_json["trigger"],
        "conditions": parsed_json["conditions"],
        "steps": parsed_json["actions"]
    }
    return json.dumps(workflow, indent=2)
