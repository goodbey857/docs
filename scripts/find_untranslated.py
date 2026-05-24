import os
import json

def find_untranslated_files():
    docs_dir = r"e:\workspace\docs\docs"
    i18n_dir = r"e:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current"
    
    untranslated_by_dir = {}
    total_untranslated = 0
    total_all = 0
    
    for root, dirs, files in os.walk(docs_dir):
        for file in files:
            if file.endswith(('.md', '.mdx')):
                total_all += 1
                abs_path = os.path.join(root, file)
                rel_path = os.path.relpath(abs_path, docs_dir)
                
                i18n_path = os.path.join(i18n_dir, rel_path)
                if not os.path.exists(i18n_path):
                    total_untranslated += 1
                    # 按照一级目录进行分类
                    parts = rel_path.split(os.sep)
                    first_dir = parts[0] if len(parts) > 1 else "root"
                    
                    if first_dir not in untranslated_by_dir:
                        untranslated_by_dir[first_dir] = []
                    untranslated_by_dir[first_dir].append(rel_path)
                    
    stats = {
        "total_files": total_all,
        "total_untranslated": total_untranslated,
        "total_translated": total_all - total_untranslated,
        "untranslated_categories": {k: len(v) for k, v in untranslated_by_dir.items()},
        "untranslated_details": untranslated_by_dir
    }
    
    output_path = r"e:\workspace\docs\scripts\untranslated_stats.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=4, ensure_ascii=False)
        
    print(f"Stats written to {output_path}")
    print(f"Total MD/MDX files: {total_all}")
    print(f"Translated: {total_all - total_untranslated}")
    print(f"Untranslated: {total_untranslated}")
    print("\nCategories with untranslated count:")
    for k, v in stats["untranslated_categories"].items():
        print(f"  {k}: {v}")

if __name__ == "__main__":
    find_untranslated_files()
