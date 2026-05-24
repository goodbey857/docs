import os

def split_mdx(src_path, dest_dir):
    os.makedirs(dest_dir, exist_ok=True)
    with open(src_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    parts = []
    current_part = []
    line_count = 0
    target_lines = 800  # 理想的每个分片行数
    
    for line in lines:
        # 如果当前分片行数已经比较多，且遇到二级、三级或四级标题，就可以安全切片
        if len(current_part) >= target_lines and line.startswith('##'):
            parts.append(current_part)
            current_part = []
        current_part.append(line)
        
    if current_part:
        parts.append(current_part)
        
    for i, part_lines in enumerate(parts):
        part_path = os.path.join(dest_dir, f"env_part_{i+1}.mdx")
        with open(part_path, 'w', encoding='utf-8') as f:
            f.writelines(part_lines)
        print(f"Created part {i+1} at {part_path} with {len(part_lines)} lines.")

if __name__ == '__main__':
    src = r"e:\workspace\docs\docs\reference\env-configuration.mdx"
    dest = r"e:\workspace\docs\scratch"
    split_mdx(src, dest)
