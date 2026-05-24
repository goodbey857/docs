# -*- coding: utf-8 -*-
zh_path = r"e:\workspace\docs\i18n\zh-Hans\docusaurus-plugin-content-docs\current\alternatives\onyx.mdx"

with open(zh_path, 'r', encoding='utf-8') as f:
    zh_lines = f.readlines()

zh_line = zh_lines[11].strip()

prefix = '<script type="application/ld+json">{JSON.stringify('
suffix = ')}</script>'
zh_json_str = zh_line[len(prefix):-len(suffix)]

import json
try:
    json.loads(zh_json_str)
except Exception as e:
    import traceback
    print("Error:", e)
    # Print the exact index where it failed
    # Python 3 json.decoder.JSONDecodeError has 'pos' attribute
    if hasattr(e, 'pos'):
        pos = e.pos
        print(f"Failed at position {pos}")
        print("Character at pos:", repr(zh_json_str[pos]))
        print("Before pos (50 chars):", repr(zh_json_str[pos-50:pos]))
        print("After pos (50 chars):", repr(zh_json_str[pos:pos+50]))
