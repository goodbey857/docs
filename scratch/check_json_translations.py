import os
import json

base_docs_dir = r"e:\workspace\docs"
i18n_dir = os.path.join(base_docs_dir, "i18n", "zh-Hans")

files_to_check = [
    os.path.join(i18n_dir, "code.json"),
    os.path.join(i18n_dir, "docusaurus-theme-classic", "footer.json"),
    os.path.join(i18n_dir, "docusaurus-theme-classic", "navbar.json"),
    os.path.join(i18n_dir, "docusaurus-plugin-content-blog", "options.json"),
    os.path.join(i18n_dir, "docusaurus-plugin-content-docs", "current.json")
]

for fp in files_to_check:
    if not os.path.exists(fp):
        print(f"❌ 不存在: {fp}")
        continue
    
    print(f"\n检查文件: {fp} (大小: {os.path.getsize(fp)} 字节)")
    with open(fp, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    # 统计有多少个 key，多少个未翻译的
    # 未翻译的标准：message 与 key 的最后一部分或者原词相似，或者包含大量英文，又或者没有被中文化
    # 其实我们可以直接把每一项的 key 和 message 打印出来（如果是小文件），或者打印出前 5 项
    items = list(data.items())
    print(f"总项数: {len(items)}")
    print("前 10 项内容:")
    for k, v in items[:10]:
        msg = v.get("message", "") if isinstance(v, dict) else v
        desc = v.get("description", "") if isinstance(v, dict) else ""
        print(f" - [{k}]: message={msg} | desc={desc}")
