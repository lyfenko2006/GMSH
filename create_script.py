import csv
coordinates  = []
with open('dataset.csv', 'r') as csv_file:
    reader = csv.reader(csv_file, delimiter=';')
    for row in reader:
        x_coord  = float(row[0].replace(',', '.'))
        y_coord  = float(row[1].replace(',', '.'))
        coordinates .append((x_coord , y_coord ))
polygon_vertices   = coordinates [:-1]
target_point  = coordinates [-1]
with open('mesh.geo', 'w') as geo_file:
    geo_file.write('SetFactory("OpenCASCADE");\n\n')
    
    for i, (x_coord , y_coord ) in enumerate(polygon_vertices  , start=1):
        geo_file.write(f'Point({i}) = {{{x_coord }, {y_coord }, 0, 1.0}};\n')
    
    n = len(polygon_vertices  )
    for i in range(n):
        start = i + 1
        end = (i + 1) % n + 1
        geo_file.write(f'Line({i+1}) = {{{start}, {end}}};\n')
    
    lines = ', '.join(str(i+1) for i in range(n))
    geo_file.write(f'Curve Loop(1) = {{{lines}}};\n')
    geo_file.write('Plane Surface(1) = {1};\n')
    
    geo_file.write(f'Point({n+1}) = {{{target_point [0]}, {target_point [1]}, 0, 0.001}};\n')
    geo_file.write(f'Point{{{n+1}}} In Surface{{1}};\n')