import json
import os

def split_tasks():
    stats_path = r"e:\workspace\docs\scripts\untranslated_stats.json"
    with open(stats_path, "r", encoding="utf-8") as f:
        stats = json.load(f)
        
    details = stats["untranslated_details"]
    
    # 1. troubleshooting (12) + security (10) -> 22 files
    subagent_1_files = details.get("troubleshooting", []) + details.get("security", [])
    
    # 2. getting-started (34) + enterprise (14) -> 48 files
    subagent_2_files = details.get("getting-started", []) + details.get("enterprise", [])
    
    # 3. reference (19) + alternatives (13) + tutorials (32) -> 64 files
    subagent_3_files = details.get("reference", []) + details.get("alternatives", []) + details.get("tutorials", [])
    
    # 4. features_part1 -> administration, authentication-access, calendar, channels, extensibility
    # 5. features_part2 -> chat-conversations, notes, open-terminal, workspace
    subagent_4_files = []
    subagent_5_files = []
    
    features_files = details.get("features", [])
    for f in features_files:
        # 根据特征路径分类
        if any(x in f for x in ["administration", "authentication-access", "calendar", "channels", "extensibility"]):
            subagent_4_files.append(f)
        else:
            subagent_5_files.append(f)
            
    # 输出 JSON 文件
    output_dir = r"e:\workspace\docs\scripts"
    tasks = {
        "subagent_1_files.json": subagent_1_files,
        "subagent_2_files.json": subagent_2_files,
        "subagent_3_files.json": subagent_3_files,
        "subagent_4_files.json": subagent_4_files,
        "subagent_5_files.json": subagent_5_files,
    }
    
    for filename, file_list in tasks.items():
        full_path = os.path.join(output_dir, filename)
        with open(full_path, "w", encoding="utf-8") as out_f:
            json.dump(file_list, out_f, indent=4, ensure_ascii=False)
        print(f"Created {full_path} with {len(file_list)} files.")

if __name__ == "__main__":
    split_tasks()
