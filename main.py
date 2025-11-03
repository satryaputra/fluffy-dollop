neighbors = {
    "A": ["B"],
    "B": ["A", "C", "D", "E"],
    "C": ["B"],
    "D": ["B"],
    "E": ["B"]
}

pos = "A"
goal = "E"
path_stack = [] # tracing untuk backtrack
visited = set()

while pos != goal:
    moved = False

    # cek semua tetangga
    for neighbor in neighbors[pos]:
        if neighbor not in visited:
            if is_green_sign(pos, neighbor):
                path_stack.append(pos)
                visited.add(pos)

                pos = neighbor
                moved = True
                break
            
            # jika lampu merah, coba tetangga lain

    if moved:
        continue

    # jika semua tetangga lampu merah dan sudah pindah posisi
    if path_stack:
        # backtrack ke pos sebelumnya
        prev = path_stack.pop()
        if is_green_sign(pos, prev):
            pos = prev
        else:
            path_stack.append(prev)
    else:
        # jika semua tetangga lampu merah dan belum pindah posisi, maka
        # mengunggu sampai lampu berganti ke hijau
        continue
    
print("Sampai di E!")