import cadquery as cq

result = cq.Workplane("XY").cylinder(height=10, radius=5)

cq.exporters.export(result, "cylinder.step")
cq.exporters.export(result, "cylinder.stl")

print("Exported cylinder.step and cylinder.stl")
