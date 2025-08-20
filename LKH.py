
import subprocess
import os
import glob
from tqdm import tqdm

C_SOLVER = "./LKH"          
TSP_DIR = "./"
OUTPUT_DIR = "LKH_outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

SAVE_OUTPUT = True

def main():
    tsp_files = glob.glob(os.path.join(TSP_DIR, "*.par"))
    tsp_files.sort() 

    cost_avg = 0

    for tsp_file in tqdm(tsp_files):
        filename = os.path.basename(tsp_file)

        cmd = [C_SOLVER] + [tsp_file]

        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=60  
            )

            if SAVE_OUTPUT:
                output_path = os.path.join(OUTPUT_DIR, filename.replace(".par", "_output.txt"))
                with open(output_path, 'w') as f:
                    f.write(f"文件: {filename}\n\n")
                    f.write("STDOUT:\n")
                    f.write(result.stdout)

                    for line in result.stdout.splitlines():
                        line = line.strip()
                        if line.startswith("Cost.min"):
                            cost_min = line.split('=')[1].strip().split(',')[0]
                            cost_avg += float(cost_min)

        except FileNotFoundError:
            break

    cost_avg /= len(tsp_files)
    print(f"COST_AVG: {cost_avg:.2f}")

if __name__ == "__main__":
    main()