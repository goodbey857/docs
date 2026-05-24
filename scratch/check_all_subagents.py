import os
import json

base_docs_dir = r"e:\workspace\docs"
target_dir = os.path.join(base_docs_dir, "i18n", "zh-Hans", "docusaurus-plugin-content-docs", "current")

stats = {}

for num in [1, 2, 3, 4, 5]:
    json_name = f"subagent_{num}_files.json"
    json_path = os.path.join(base_docs_dir, "scripts", json_name)
    if not os.path.exists(json_path):
        print(f"[WARNING] {json_name} 不存在")
        continue
        
    with open(json_path, "r", encoding="utf-8") as f:
        files = json.load(f)
        
    completed = []
    missing = []
    
    for rel_path in files:
        rel_path_norm = rel_path.replace("\\", os.sep).replace("/", os.sep)
        abs_target_path = os.path.join(target_dir, rel_path_norm)
        if os.path.exists(abs_target_path):
            completed.append(rel_path)
        else:
            missing.append(rel_path)
            
    stats[num] = {
        "total": len(files),
        "completed": len(completed),
        "missing_files": missing
    }

print("=== 全局 Docusaurus 汉化工程进度统计 ===")
total_all = 0
completed_all = 0
for num, info in stats.items():
    pct = (info["completed"] / info["total"]) * 100 if info["total"] > 0 else 0
    print(f"Subagent {num} (任务文件数: {info['total']}) | 已完成: {info['completed']} ({pct:.2f}%)")
    total_all += info["total"]
    completed_all += info["completed"]
    
print("-" * 40)
total_pct = (completed_all / total_all) * 100 if total_all > 0 else 0
print(f"全量总文件数: {total_all} | 已完成: {completed_all} | 剩余未完成: {total_all - completed_all} ({total_pct:.2f}%)")
