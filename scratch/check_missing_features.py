import os
import json

base_docs_dir = r"e:\workspace\docs"
target_dir = os.path.join(base_docs_dir, "i18n", "zh-Hans", "docusaurus-plugin-content-docs", "current")

missing_files_all = []

for num in [4, 5]:
    json_name = f"subagent_{num}_files.json"
    json_path = os.path.join(base_docs_dir, "scripts", json_name)
    with open(json_path, "r", encoding="utf-8") as f:
        files = json.load(f)
    for rel_path in files:
        rel_path_norm = rel_path.replace("\\", os.sep).replace("/", os.sep)
        abs_target_path = os.path.join(target_dir, rel_path_norm)
        if not os.path.exists(abs_target_path):
            missing_files_all.append(rel_path)

print(f"总计找到 {len(missing_files_all)} 个未翻译的 features 文件。")
# 将它们写入临时文件
missing_out_path = os.path.join(base_docs_dir, "scratch", "untranslated_features_list.json")
with open(missing_out_path, "w", encoding="utf-8") as out_f:
    json.dump(missing_files_all, out_f, indent=4, ensure_ascii=False)
print(f"未翻译列表已写入：{missing_out_path}")

# 检查 code.json
code_json_path = os.path.join(base_docs_dir, "i18n", "zh-Hans", "code.json")
if os.path.exists(code_json_path):
    print(f"找到 code.json！大小为 {os.path.getsize(code_json_path)} 字节。")
else:
    print("❌ 未在 e:\\workspace\\docs\\i18n\\zh-Hans\\code.json 找到 code.json")
