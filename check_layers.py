import fiona

gdb_path = "data/gis/hydrorivers/HydroRIVERS_v10.gdb"

layers = fiona.listlayers(gdb_path)

print("Layers found inside GDB:")
print(layers)
