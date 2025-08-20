import torch
import os
import random

def save_problem(batch_size, depot_xy, node_xy, node_demand):
    output_dir = "./LKH"
    os.makedirs(output_dir, exist_ok=True)

    for i in range(batch_size):
        # 放大方便整数运算
        coords_list = (1000*node_xy).tolist()
        depot_list = (1000*depot_xy).tolist()
        node_demand_list = (100*node_demand).tolist()

        filename = f"cvrp20_{i+1:03d}.tsp"
        filepath = os.path.join(output_dir, filename)

        par_filename = f"cvrp20_{i+1:03d}.par"
        par_filepath = os.path.join(output_dir, par_filename)

        with open(par_filepath, 'w') as f:
            f.write("SPECIAL\n")
            f.write(f"PROBLEM_FILE = cvrp20_{i+1:03d}.tsp\n")
            f.write(f"OUTPUT_TOUR_FILE = route_{i+1:03d}\n")
            
        with open(filepath, 'w') as f:
            f.write(f"NAME : cvrp20_{i+1:03d}\n")
            f.write(f"COMMENT : {node_demand.shape[1]+1}-city problem generated with PyTorch\n")
            f.write("TYPE : CVRP\n")
            f.write(f"DIMENSION : {node_demand.shape[1]+1}\n")
            f.write(f"CAPACITY : 100\n")
            f.write("EDGE_WEIGHT_TYPE : EUC_2D\n")
            f.write("NODE_COORD_SECTION\n")

            f.write(f"1 {depot_list[i][0][0]:.5e} {depot_list[i][0][1]:.5e}\n")
            for idx, (x, y) in enumerate(coords_list[i], start=2):
                f.write(f"{idx} {x:.5e} {y:.5e}\n")

            f.write("DEMAND_SECTION\n")
            f.write(f"1 0\n")
            for idx, x in enumerate(node_demand_list[i], start=2):
                f.write(f"{idx} {int(x)} \n")

            f.write("DEPOT_SECTION \n")
            f.write("1\n")  
            f.write("-1\n")
            f.write("EOF\n")

    print(f"Generated: {filepath}")
