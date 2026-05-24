import os
import json

base_docs_dir = r"e:\workspace\docs"
json_path = os.path.join(base_docs_dir, "scripts", "subagent_3_files.json")
target_dir = os.path.join(base_docs_dir, "i18n", "zh-Hans", "docusaurus-plugin-content-docs", "current")
scratch_dir = os.path.join(base_docs_dir, "scratch")

with open(json_path, "r", encoding="utf-8") as f:
    files_list = json.load(f)

completed_count = 0
missing_files = []

# 检查 10 个 env 分片并尝试合成
env_parts_ready = True
env_parts = []
for i in range(1, 11):
    part_path = os.path.join(scratch_dir, f"zh_env_part_{i}.mdx")
    if os.path.exists(part_path):
        env_parts.append(part_path)
    else:
        env_parts_ready = False

print("--- 检查 env-configuration 分片状态 ---")
for i in range(1, 11):
    part_path = os.path.join(scratch_dir, f"zh_env_part_{i}.mdx")
    status = "存在" if os.path.exists(part_path) else "缺失 ❌"
    print(f"zh_env_part_{i}.mdx: {status}")

if env_parts_ready:
    print("\n[INFO] 10 个 env-configuration 分片全部就绪，正在合成最终文件...")
    final_env_target = os.path.join(target_dir, "reference", "env-configuration.mdx")
    os.makedirs(os.path.dirname(final_env_target), exist_ok=True)
    
    # 按照顺序拼接 10 个分片，每个分片之间加上换行
    combined_content = ""
    for part_file in env_parts:
        with open(part_file, "r", encoding="utf-8") as pf:
            combined_content += pf.read() + "\n\n"
            
    with open(final_env_target, "w", encoding="utf-8") as out_f:
        out_f.write(combined_content.strip())
    print(f"[SUCCESS] 合成成功！已写出到：{final_env_target}")
else:
    print("\n[WARNING] env-configuration 分片尚未全部就绪，跳过合成。")

print("\n--- 检查所有 64 个文件在 i18n 目录下的状态 ---")
for rel_path in files_list:
    # 替换路径分隔符，兼容 Windows/Linux
    rel_path_norm = rel_path.replace("\\", os.sep).replace("/", os.sep)
    abs_target_path = os.path.join(target_dir, rel_path_norm)
    
    if os.path.exists(abs_target_path):
        completed_count += 1
    else:
        missing_files.append(rel_path)

total_files = len(files_list)
print(f"\n统计结果:")
print(f"总文件数: {total_files}")
print(f"已完成: {completed_count} ({(completed_count/total_files)*100:.2f}%)")
print(f"未完成: {len(missing_files)}")

if missing_files:
    print("\n未完成的文件列表:")
    for mf in missing_files:
        print(f" - {mf}")
else:
    print("\n[SUCCESS] 恭喜！所有文件均已汉化并写出到目标目录！")
