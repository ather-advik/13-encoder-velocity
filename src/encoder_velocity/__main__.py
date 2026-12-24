import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Estimate signed wheel angular velocity from encoder count difference and elapsed time.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
