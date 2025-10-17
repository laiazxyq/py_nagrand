def find_duplicate_lines_from_codeblock(codeblock):
    seen = set()
    duplicates = set()

    lines = codeblock.strip().splitlines()
    for line in lines:
        line = line.strip()
        if line in seen:
            duplicates.add(line)
        else:
            seen.add(line)

    if duplicates:
        print("❗ Found duplicate lines:")
        for dup in sorted(duplicates):
            print(f"  - {dup}")
    else:
        print("✅ No duplicate lines found.")

# 🧱 模拟代码块（可以替换为你的多行字符串）
code_block = """
//
//  Header.h
//  libcmark_extend
//
//  Created by lhl on 2025/7/30.
//

#ifndef libcmark_extend_h
#define libcmark_extend_h

#include "autolink.h"
#include "buffer.h"
#include "chunk.h"
#include "cmark_ctype.h"
#include "cmark-gfm_export.h"
#include "cmark-gfm_version.h"
#include "cmark-gfm-core-extensions.h"
#include "cmark-gfm-extension_api.h"
#include "cmark-gfm-extensions_export.h"
#include "cmark-gfm.h"
#include "config.h"
#include "ext_scanners.h"
#include "footnotes.h"
#include "houdini.h"
#include "html.h"
#include "inlines.h"
#include "iterator.h"
#include "map.h"
#include "node.h"
#include "parser.h"
#include "plugin.h"
#include "references.h"
#include "registry.h"
#include "render.h"
#include "scanners.h"
#include "strikethrough.h"
#include "syntax_extension.h"
#include "table.h"
#include "tagfilter.h"
#include "tasklist.h"
#include "utf8.h"


#include "utf8cpp.h"
#include "string_utils.hpp"
#include "c_log.h"
#include "url.hpp"
#include "cpp17.h"
#include "core.h"
#include "unchecked.h"
#include "cpp11.h"
#include "cpp20.h"
#include "checked.h"
#include "mimes.h"
#include "mimesX.h"
#include "mimes4.h"
#include "MIMEType.h"
#include "mimes0.h"
#include "inlineimage.h"
#include "highlight.h"
#include "sup_ext.h"
#include "checkbox.h"
#include "extra-extensions.h"
#include "mention.h"
#include "math_ext.h"
#include "emoji.h"
#include "syntaxhighlight.h"
#include "emoji_utils.hpp"
#include "sub_ext.h"
#include "b64.h"

#endif /* libcmark_extend_h */

"""

# 🚀 检查重复
find_duplicate_lines_from_codeblock(code_block)
