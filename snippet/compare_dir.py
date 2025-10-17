import os

# 🔧 修改这里，指定两个文件夹路径
DIR1 = "/Users/lailai/Code/libs/libcmark_extend/Sources/libcmark_extend/new"
DIR2 = "/Users/lailai/Code/libs/cmark-extra_new"

def collect_source_files(directory):
    files = set()
    for root, _, filenames in os.walk(directory):  # ✅ 会自动递归所有子目录
        for filename in filenames:
            if filename.endswith(('.h', '.c')):
                files.add(filename)
    return files

def compare_directories(dir1, dir2):
    files1 = collect_source_files(dir1)
    files2 = collect_source_files(dir2)

    only_in_dir1 = files1 - files2
    only_in_dir2 = files2 - files1
    in_both = files1 & files2

    print("✅ Common files in both:")
    for f in sorted(in_both):
        print(f"  - {f}")
    print()

    print(f"❌ Files only in {dir1}:")
    for f in sorted(only_in_dir1):
        print(f"  - {f}")
    print()

    print(f"❌ Files only in {dir2}:")
    for f in sorted(only_in_dir2):
        print(f"  - {f}")
    print()

if __name__ == "__main__":
    compare_directories(DIR1, DIR2)