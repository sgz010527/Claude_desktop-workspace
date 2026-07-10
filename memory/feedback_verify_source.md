---
name: feedback-verify-source
description: 语音转写文本不可靠，应优先以原始视频/源文件为准
metadata: 
  node_type: memory
  type: feedback
  originSessionId: f6946056-81aa-4023-9ec3-7df2a486e875
---

# 语音转写不可靠，需核实原始来源

语音转写文本（speech-to-text）存在大量识别错误，尤其是英文专业术语（如 "Enthalpy" 被误识别为 "Energy"）。

**Why:** 课程 03 分析中，语音转写将 "Final Enthalpy" 错误识别为 "Final Energy"/"Final安扫皮"，导致结论出错。用户查阅原视频后纠正。

**How to apply:** 涉及语音转写、OCR、自动提取等间接来源的信息，必须先与原始源（视频、截图、原文）核实后再下结论，标注来源类型（"转写文本显示..."vs."视频中明确说..."）。如有疑问先承认不确定性，而非默认间接来源正确。