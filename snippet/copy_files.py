import os
import shutil

# ✅ 设置参数
SOURCE_DIR = "/Users/lailai/Code/libs/cmark-extra_new/"
TARGET_DIR = "/Users/lailai/Code/libs/libcmark_extend/Sources/libcmark_extend/include-extra/"
FILE_EXTENSIONS = (".h", ".hpp")

# SOURCE_DIR = "/Users/lailai/Code/libs/cmark-extra_new/"
# TARGET_DIR = "/Users/lailai/Code/libs/libcmark_extend/Sources/libcmark_extend/cmark-extra/"
# FILE_EXTENSIONS = (".c", ".cpp")


def copy_selected_files_with_structure(source_dir, dest_dir, extensions):
    if not os.path.isdir(dest_dir):
        print(f"❌ Error: Target directory does not exist: {dest_dir}")
        return

    for root, _, files in os.walk(source_dir):
        for file in files:
            if file.endswith(extensions):
                src_path = os.path.join(root, file)

                # 计算相对路径并构造目标路径（保留子目录）
                rel_path = os.path.relpath(root, source_dir)
                dest_subdir = os.path.join(dest_dir, rel_path)
                os.makedirs(dest_subdir, exist_ok=True)

                dest_path = os.path.join(dest_subdir, file)

                if os.path.exists(dest_path):
                    print(f"⚠️  Skipping (already exists): {dest_path}")
                else:
                    shutil.copy2(src_path, dest_path)
                    print(f"✅ Copied: {src_path} -> {dest_path}")

if __name__ == "__main__":
    copy_selected_files_with_structure(SOURCE_DIR, TARGET_DIR, FILE_EXTENSIONS)