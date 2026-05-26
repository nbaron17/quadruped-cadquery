import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from robot.assembly import build

assy = build()

# CQ-editor picks up `result` automatically
result = assy
