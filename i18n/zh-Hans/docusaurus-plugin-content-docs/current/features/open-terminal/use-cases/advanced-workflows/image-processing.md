---
sidebar_position: 7
title: "Image Processing"
---

# 📸 批量处理图片 {#batch-process-images}

批量调整尺寸、添加水印、格式转换，或为文件夹中的所有图片生成缩略图。

> **您：** $Image Processor <br/>
> 我 /photos 目录下有产品照片。请将它们的大小调整为 800x800，添加水印，并生成缩略图。

## AI 执行的操作 {#what-the-ai-does}

1. 使用已预装的 PIL/Pillow 处理所有图片
2. 创建带有水印的完整尺寸版本图片
3. 创建指定尺寸大小的缩略图
4. 生成一张索引图（Contact Sheet，即所有缩略图组合而成的网格图）
5. 汇报处理的文件总数和节省的存储体积

{/* TODO: Screenshot — File browser showing three output folders: processed/ (watermarked), thumbnails/ (200x200), plus a contact_sheet.png previewed as a grid of product images. */}

## 技能指令内容 {#skill-content}

将以下内容复制到 **Workspace → Skills → Create** 中：

```markdown
---
name: image-processor
description: 批量处理图片 - 调整尺寸、添加水印、转换格式并生成缩略图
---

## 图像处理

当处理图片文件时：

1. **首先进行概览调研**：统计文件总数、检查各自格式并记录总体积大小
2. **先测试性处理单个文件**：在大批处理前，先展示一张处理成功的效果图以确认符合预期
3. **使用 Pillow (PIL)**：
   - 保持纵横比调整尺寸（使用 thumbnail 或 fit 方案）
   - 添加水印：在右下角位置添加半透明文本水印
   - 格式转换：在 PNG 转换为 JPEG 时注意优雅地处理 RGBA 到 RGB 的转换
4. **组织输出结构**：将处理完成的文件整理到清晰的子目录下（如 processed/、thumbnails/ 等）
5. **生成一份总结**：列出已处理的文件数、以及处理前后的文件体积对比
6. **针对大批量处理**，实时报告当前的进度：“已处理 25/50...”

请务必先预览处理第一张图片的结果，并在获得确认后启动批量处理。
```
