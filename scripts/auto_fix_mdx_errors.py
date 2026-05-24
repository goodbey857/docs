import re

def fix_errors():
    fixes = [
        # 1. events.mdx
        {
            "file": r"E:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current\features\extensibility\plugin\development\events.mdx",
            "replace": [
                # 把表格内的所有 `{` 替换为 `&#123;`，`}` 替换为 `&#125;`
                ('`{"description": str, "done": bool, "hidden": bool}`', '`&#123;"description": str, "done": bool, "hidden": bool&#125;`'),
                ('`{"content": "待拼接的纯文本"}`', '`&#123;"content": "待拼接的纯文本"&#125;`'),
                ('`{"content": "覆盖后的完整新文本"}`', '`&#123;"content": "覆盖后的完整新文本"&#125;`'),
                ('`{"files": [...]}`', '`&#123;"files": [...]&#125;`'),
                ('`{"title": "新标题"}`', '`&#123;"title": "新标题"&#125;`'),
                ('`{"type": "info" | "success" | "error" | "warning", "content": "提示文字"}`', '`&#123;"type": "info" &#124; "success" &#124; "error" &#124; "warning", "content": "提示文字"&#125;`'),
                ('`{"title": "框标题", "message": "提示说明文字"}`', '`&#123;"title": "框标题", "message": "提示说明文字"&#125;`'),
                ('`{"title": "标题", "message": "提示", "placeholder": "占位提示", "value": ..., "type": "password"}`', '`&#123;"title": "标题", "message": "提示", "placeholder": "占位提示", "value": ..., "type": "password"&#125;`'),
                ('`{"code": "待执行的 JavaScript 源码字符串"}`', '`&#123;"code": "待执行的 JavaScript 源码字符串"&#125;`'),
                ('`{"favorite": bool}`', '`&#123;"favorite": bool&#125;`'),
            ]
        },
        # 2. firefox-sidebar.md
        {
            "file": r"E:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current\tutorials\integrations\dev-tools\firefox-sidebar.md",
            "replace": [
                ("browser.ml.chat.prompts.{#}", "browser.ml.chat.prompts.<index>"),
                ("`{\\\"id\\\":\\\"My Prompt\\\", \\\"value\\\": \\\"This is my custom prompt.\\\", \\\"label\\\": \\\"My Prompt\\\"}`", "`` `{\"id\":\"My Prompt\", \"value\": \"This is my custom prompt.\", \"label\": \"My Prompt\"}` ``"),
            ]
        },
        # 3. searxng.md
        {
            "file": r"E:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current\features\chat-conversations\web-search\providers\searxng.md",
            "replace": [
                ("http://localhost:8080（或您之前设置的端口号）", "`http://localhost:8080`（或您之前设置的端口号）"),
            ]
        },
        # 4. filters.md
        {
            "file": r"E:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current\features\extensibility\pipelines\filters.md",
            "replace": [
                ("/img/docs/pipelines-filters.png", "/images/pipelines/pipelines-filters.png"),
            ]
        },
        # 5. pipelines/index.mdx
        {
            "file": r"E:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current\features\extensibility\pipelines\index.mdx",
            "replace": [
                ("/img/docs/pipelines-header.png", "/images/pipelines/pipelines-header.png"),
            ]
        },
        # 6. pipes.md
        {
            "file": r"E:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current\features\extensibility\pipelines\pipes.md",
            "replace": [
                ("/img/docs/pipelines-pipes.png", "/images/pipelines/pipelines-pipes.png"),
            ]
        },
        # 7. plugin/tools/index.mdx
        {
            "file": r"E:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current\features\extensibility\plugin\tools\index.mdx",
            "replace": [
                ("/img/docs/builtin_tools.png", "/images/features/plugin/tools/builtin_tools.png"),
            ]
        },
        # 8. faq.mdx
        {
            "file": r"E:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current\features\extensibility\plugin\tools\openapi-servers\faq.mdx",
            "replace": [
                ("https://yourdomain.com），您的", "`https://yourdomain.com`），您的"),
            ]
        },
        # 9. continue-dev.md
        {
            "file": r"E:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current\tutorials\integrations\dev-tools\continue-dev.md",
            "replace": [
                ("/img/docs/continue_dev_extension_input_field.png", "/images/tutorials/continue-dev/continue_dev_extension_input_field.png"),
            ]
        }
    ]

    for item in fixes:
        file_path = item["file"]
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            
            orig_content = content
            for old, new in item["replace"]:
                content = content.replace(old, new)
                
            if content != orig_content:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(content)
                print(f"Fixed errors in {file_path}")
            else:
                print(f"No changes needed for {file_path} (maybe already fixed or patterns not found)")
        except Exception as e:
            print(f"Error fixing {file_path}: {e}")

if __name__ == "__main__":
    fix_errors()
