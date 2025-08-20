import torch
import os

def save_problem(batch_size, problem_size, problem):
    output_dir = "./LKH"
    os.makedirs(output_dir, exist_ok=True)

    for i in range(batch_size):
        # 放大方便整数运算
        coords_list = (1000*problem).tolist()

        filename = f"pr20_{i+1:03d}.tsp"
        filepath = os.path.join(output_dir, filename)

        par_filename = f"pr20_{i+1:03d}.par"
        par_filepath = os.path.join(output_dir, par_filename)

        with open(par_filepath, 'w') as f:
            f.write("SPECIAL\n")
            f.write(f"PROBLEM_FILE = pr20_{i+1:03d}.tsp\n")
            f.write(f"OUTPUT_TOUR_FILE = route_{i+1:03d}\n")
            
            

        with open(filepath, 'w') as f:
            f.write(f"NAME : pr20_{i+1:03d}\n")
            f.write(f"COMMENT : {problem_size}-city problem generated with PyTorch\n")
            f.write("TYPE : TSP\n")
            f.write(f"DIMENSION : {problem_size}\n")
            f.write("EDGE_WEIGHT_TYPE : EUC_2D\n")
            f.write("NODE_COORD_SECTION\n")

            for idx, (x, y) in enumerate(coords_list[i], start=1):
                f.write(f"{idx} {x:.5e} {y:.5e}\n")

            f.write("DEPOT_SECTION \n")
            f.write("1\n")  
            f.write("-1\n")
            f.write("EOF\n")

    print(f"Generated: {filepath}")
