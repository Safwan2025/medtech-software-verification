"""Check synthetic acquisition events against an independent state oracle."""
import argparse
import json
from pathlib import Path
TRANSITIONS = {
    ("Idle","start"):"Live", ("Live","freeze"):"Frozen",
    ("Frozen","resume"):"Live", ("Fault","reset"):"Idle"
}
def verify(events):
    state, count = "Idle", 0
    for i, event in enumerate(events):
        if not isinstance(event, dict) or set(event) != {"action","state","frames"}:
            raise ValueError(f"event {i}: invalid schema")
        action = event["action"]
        if action not in {"start","freeze","resume","fault","reset","ingest"}:
            raise ValueError(f"event {i}: unknown action")
        if action == "fault":
            state = "Fault"
        elif action == "ingest" and state == "Live":
            count += 1
        else:
            previous = state
            state = TRANSITIONS.get((state,action),state)
            if previous == "Fault" and action == "reset":
                count = 0
        if type(event["frames"]) is not int or event["state"] != state or event["frames"] != count:
            raise ValueError(f"event {i}: expected {state}/{count}, got {event}")
    return {"result":"pass","events":len(events),"state":state,"frames":count}
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("trace",type=Path)
    args = parser.parse_args()
    try:
        events=json.loads(args.trace.read_text())
        if not isinstance(events,list): raise ValueError("trace must be a list")
        print(json.dumps(verify(events),indent=2))
    except (ValueError,OSError) as exc:
        print(json.dumps({"result":"fail","error":str(exc)}))
        return 1
    return 0
if __name__=="__main__":
    raise SystemExit(main())
