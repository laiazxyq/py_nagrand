import os
from collections import defaultdict

def find_duplicate_filenames(directory):
    filename_map = defaultdict(list)

    # 遍历目录及其所有子目录
    for root, _, files in os.walk(directory):
        for file in files:
            filename_map[file].append(os.path.join(root, file))

    # 找出重复文件名
    duplicates = {name: paths for name, paths in filename_map.items() if len(paths) > 1}

    if duplicates:
        print("❗ Found duplicate filenames:")
        for name, paths in duplicates.items():
            print(f"\n🔁 {name} found in:")
            for path in paths:
                print(f"   - {path}")
    else:
        print("✅ No duplicate filenames found.")

# 🧪 修改为你要检查的目录
check_dir = "/Users/lailai/Code/libs/libcmark_extend/Sources"
find_duplicate_filenames(check_dir)
