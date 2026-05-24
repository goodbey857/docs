import os
import json
import math

base_docs_dir = r"e:\workspace\docs"
scratch_dir = os.path.join(base_docs_dir, "scratch")
untranslated_json_path = os.path.join(scratch_dir, "untranslated_features_list.json")

if not os.path.exists(untranslated_json_path):
    print("❌ 错误：找不到未翻译列表文件")
    exit(1)

with open(untranslated_json_path, "r", encoding="utf-8") as f:
    files_list = json.load(f)

total_files = len(files_list)
print(f"总计需要处理的未翻译 features 文件: {total_files}")

# 均分为 8 组
num_groups = 8
group_size = math.ceil(total_files / num_groups)

groups = [files_list[i:i + group_size] for i in range(0, total_files, group_size)]

for i, group in enumerate(groups):
    group_num = i + 1
    group_file_path = os.path.join(scratch_dir, f"features_group_{group_num}.json")
    with open(group_file_path, "w", encoding="utf-8") as out_f:
        json.dump(group, out_f, indent=4, ensure_ascii=False)
    print(f"Group {group_num} | 文件数量: {len(group)} | 写入目标: {group_file_path}")

print("\n[SUCCESS] 所有分组 JSON 已成功落地于 scratch 目录！")
