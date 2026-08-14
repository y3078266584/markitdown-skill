# 🔄 MarkItDown Skill

<p align="center">
  <i>将二进制文件转换为 Markdown，让 Codex 轻松读取与分析</i>
</p>

---

## 📖 背景

本项目基于 **微软（Microsoft）开源的 [MarkItDown](https://github.com/microsoft/markitdown) 工具** 封装而来。

MarkItDown 是一个 Python 库/命令行工具，能够把多种**二进制或非纯文本格式**（PDF、Word、Excel、PPT、图片、音频、EPUB、HTML、ZIP 等）转换为 **Markdown** 文本。它被广泛用于文档解析、AI 数据处理、检索增强生成（RAG）等场景。

但 MarkItDown 本身只是一个技术工具，并不能直接被 AI 编码助手（如 Codex）自动调用识别。本项目在其之上做了一层 **Skill 化封装**，让 Codex 在遇到需要读取二进制文件时，能自动识别、触发并调用转换脚本，从而读取和理解内容。

---

## 🎯 设计目标

| 目标 | 说明 |
| --- | --- |
| **零门槛使用** | 用户只需要提及文件或给出路径，Codex 自动完成转换 |
| **无侵入** | 不改动 MarkItDown 底层，仅做薄封装 |
| **可维护** | 单一脚本、单一入口，依赖最小 |
| **可扩展** | 支持格式与 MarkItDown 内置能力保持一致，便于后续扩展 |

---

## 🔧 工作原理

```
用户请求读取文件（如 .pdf）
        │
        ▼
Codex 匹配 SKILL.md 中的触发词
        │
        ▼
调用 markitdown_tool.py <文件路径>
        │
        ▼
内部调用 MarkItDown 库进行转换
        │
        ▼
输出 JSON：{ "markdown": "...", "source": "..." }
        │
        ▼
Codex 读取 Markdown 并进行分析/总结
```

核心脚本 `markitdown_tool.py` 暴露一个函数：

```python
def convert_file_to_markdown(file_path: str) -> str:
    """将指定文件转换为 Markdown 文本，失败时返回错误信息"""
```

作为命令行运行：

```bash
python markitdown_tool.py <文件路径>
```

返回：

```json
{
  "markdown": "# 标题\n\n转换后的内容...",
  "source": "C:\\Users\\Example\\document.pdf"
}
```

---

## 📦 支持的文件类型

| 类别 | 扩展名 |
| --- | --- |
| 文档 | `.pdf` `.docx` `.doc` |
| 表格 | `.xlsx` `.xls` |
| 演示 | `.pptx` `.ppt` |
| 图片 | `.jpg` `.jpeg` `.png` `.webp` `.bmp` `.tiff` `.gif` |
| 音频 | `.mp3` `.wav` `.m4a` `.flac` |
| 其他 | `.epub` `.rtf` `.html` `.htm` `.csv` `.json` `.xml` `.zip` |

> 完整触发词见 `SKILL.md` 的 `description` 字段，这是 Codex 匹配此 Skill 的唯一依据。

---

## 🚀 安装

本 Skill 为独立 GitHub 仓库，安装方式：

```bash
codex skills install --repo y3078266584/markitdown-skill --path .
```

**前置依赖**：本机需要安装 MarkItDown Python 包：

```bash
pip install markitdown
```

> ⚠️ 安装后需重启 Codex 才能识别新 Skill。

---

## 🧩 目录结构

```
markitdown-skill/
├── SKILL.md                  # Skill 描述（含触发词）
├── agents/
│   └── openai.yaml          # Codex 插件元数据
├── markitdown_tool.py        # 转换入口脚本（薄封装）
└── README.md                 # 本说明文件
```

---

## ✍️ 使用示例

在 Codex 中直接提到文件即可触发，例如：

- "帮我读一下 `report.pdf` 的内容"
- "分析这个 Excel 里的销售数据"
- "把这段音频转成文字总结一下"

Codex 将自动调用本 Skill 完成转换并继续处理。

---

## ⚠️ 注意事项

- **大文件**：转换可能耗时较长，请耐心等待。
- **网络/依赖**：首次使用需确保 `markitdown` 包已安装。
- **编码**：`SKILL.md` 必须为 UTF-8 无 BOM 编码，否则 Codex 可能解析失败。
- **故障排查**：可手动执行 `python markitdown_tool.py <文件> --debug`（如支持）或直接运行脚本查看 JSON 输出定位问题。

---

## 🔗 相关链接

- 上游工具：https://github.com/microsoft/markitdown
- Skill 索引仓库：[y3078266584/muzhi-skills](https://github.com/y3078266584/muzhi-skills)
