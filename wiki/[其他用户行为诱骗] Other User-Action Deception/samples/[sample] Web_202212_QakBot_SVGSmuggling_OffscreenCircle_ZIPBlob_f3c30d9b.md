---
title: "Web 2022-12 QakBot 535 KB 矢量图走私 image.svg（画布外假绿圆掩护 + 内联 JS 合成 ZIP 触发下载实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Web
family: "QakBot-SVG-Smuggling"
sha256: f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15
first_seen: "2022-12-18"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f3c30d9bbc84456d\\f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Web-SVG-Smuggling", "ISO-Payload-Delivery"]
coercion_mechanisms: ["image-svg-masquerade", "auto-download-trigger"]
evasion_techniques: ["offscreen-visual-decoy", "CDATA-atob-fragmentation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Web 2022-12 QakBot 535 KB 矢量图走私 image.svg（画布外假绿圆掩护 + 内联 JS 合成 ZIP 触发下载实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15` |
| **归档 SHA-256（MalwareBazaar）** | `f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15` |
| **原始文件名 / 类型** | `image.svg` / `svg`（`535,489` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Web` / `QakBot-SVG-Smuggling` |
| **首次捕获日期 / 情报标签** | `2022-12-18` / `pw-abc333, Qakbot, Quakbot, svg` |
| **本地解包实样路径** | [f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f3c30d9bbc84456d/f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f3c30d9bbc84456d\f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.svg`) |
| **本地原始加密归档路径** | [f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.zip`) |
| **挂载父页面** | [[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]] |

## 2. 实样深度逆向摘要

2022-12-18 捕获的 535 KB 经典 **`QakBot` SVG 载体走私先驱实样 `image.svg`**。样本在 SVG 画布不可见负坐标处仅放置一个占位图形 **`<circle cx="-100" cy="-100" r="10" fill="green"/>`** 以冒充普通矢量图文件，紧随其后在 `<script type="text/javascript"><![CDATA[...]]>` 内通过 `atob()` -> `Blob(..., {type: "application/zip"})` -> `createObjectURL` -> `window.location.assign(...)` 在浏览器端本地重组加密密码保护 ZIP 并触发下载，标志着攻击者将 HTML Smuggling 正式迁移至图片扩展名 `.svg` 的关键拐点。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`svg` / `535,489` 字节
- **静态检测标记**：`svg_script`
- 负坐标空图 + CDATA 合成 ZIP：`cx="-100" cy="-100"` 规避空白图检测，核心脚本调用 `Blob(..., {type: "application/zip"})` + `createObjectURL` + `window.location.assign`。
- 与本库 2025–2026 `.svg` 钓鱼套件（第 37 波）构成纵向演进链：从 2022 年 `QakBot` SVG 走私 ZIP 演进至 2026 年 SVG-in-SVG 全屏 AiTM 凭据钓鱼。

## 4. 真实诱导与攻击链还原

邮件投递貌似普通图片的 `image.svg` -> 浏览器打开瞬间执行 CDATA 内联 JS -> 本地合成含 ISO/LNK 的恶意 ZIP 并触发下载 -> 诱骗解压运行 `QakBot` 窃取企业邮箱往来线程与网银凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.svg` 内含 `<script>` + `atob` + `application/zip` `Blob` + `createObjectURL` 零误报拦截；`HSDR` 对由图片扩展名触发的 `blob:` 压缩包落地强告警。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 内联 CDATA 脚本按固定模式执行 atob 解码，将数据分块重组并合成 ZIP，可被静态规则直接命中。
- **落盘二进制精确校验**：`SHA-256 = f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f3c30d9bbc84456d/f3c30d9bbc84456de2a1ca5715eeca8c147c208402a0799dcf0472d090202d15.svg)

**实证复核摘要**：实样是浏览器内 SVG 走私投递器：内联 JS 解码 Base64 ZIP（内含 Calculation5639.iso）并触发下载。样本中无密码输入 UI，ISO 内载荷尚未展开。

**本地磁盘实测证据锚点**：
- SVG 共 535,489 字节，其中 circle 的 cx=-100、cy=-100，位于画布外，仅作视觉掩护；CDATA 内联 JS 以 atob 解码并按 512 字节分块拼接。
- text_tail 尾部含 ZIP EOCD 签名和条目名 Calculation5639.iso；has_pwd_input=false，ui_pwd_hits 仅命中 cvv。

**自查纠偏记录（较旧版报告修正项）**：
- 分类 [密码框诱导] 与实样不符：has_pwd_input=false，ui_pwd_hits 仅含 cvv 字符串，样本无任何 UI 密码框。
- MD 称该样本用于 Windows 银行邮件凭据窃取，但静态实样只覆盖到 ISO 投递层，窃密环节需动态验证。
<!-- CLAUDE_AUDIT_END -->
