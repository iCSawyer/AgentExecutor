def count_lines(file_path):
    total_lines = 0
    with open(file_path, "r") as file:
        for line in file:
            if line.strip().startswith("_l_("):
                total_lines += 1
    return total_lines
