import os
import json

base_src = r"e:\workspace\docs\docs"
base_dst = r"e:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current"
json_path = r"e:\workspace\docs\scratch\features_subgroup_1.json"

with open(json_path, 'r', encoding='utf-8') as f:
    files = json.load(f)

results = []
for rel_path in files:
    src_file = os.path.join(base_src, rel_path)
    dst_file = os.path.join(base_dst, rel_path)
    
    src_exists = os.path.exists(src_file)
    dst_exists = os.path.exists(dst_file)
    
    is_translated = False
    details = ""
    if dst_exists:
        try:
            with open(dst_file, 'r', encoding='utf-8') as df:
                content = df.read()
            # 简单判断是否包含中文字符
            has_chinese = any('\u4e00' <= char <= '\u9fff' for char in content)
            if has_chinese:
                is_translated = True
                details = "Already has Chinese characters"
            else:
                details = "Exists but no Chinese characters"
        except Exception as e:
            details = f"Error reading dst: {e}"
    else:
        details = "Dst does not exist"
        
    results.append({
        "rel_path": rel_path,
        "src_exists": src_exists,
        "dst_exists": dst_exists,
        "is_translated": is_translated,
        "details": details
    })

print(json.dumps(results, indent=2, ensure_ascii=False))
