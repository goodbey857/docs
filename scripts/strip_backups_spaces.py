import re

def strip_spaces():
    file_path = r"E:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current\tutorials\maintenance\backups.md"
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    new_lines = []
    for line in lines:
        # 如果这一行以空格开头，剥离它（如果是代码块内的缩进，通常不会有首个空格的全局缩进，所以我们只对非空行首的一个空格进行安全剔除）
        # 我们安全匹配：如果行首有一个空格，后面不是空格，就剔除这个空格
        if line.startswith(" ") and not line.startswith("  "):
            new_lines.append(line[1:])
        else:
            new_lines.append(line)
            
    with open(file_path, "w", encoding="utf-8") as f:
        f.writelines(new_lines)
    print("Stripped single leading spaces from backups.md successfully!")

if __name__ == "__main__":
    strip_spaces()
