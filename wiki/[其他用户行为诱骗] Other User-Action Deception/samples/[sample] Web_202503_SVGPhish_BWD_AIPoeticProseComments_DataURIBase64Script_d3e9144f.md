---
type: sample-analysis
title: "Web 2025-03 生成式英文散文注释对抗 SVG 钓鱼 bwd.svg（4 KB 随机抒情句子 XML 注释 + data: Base64 内联脚本动态注入 href 实样）"
track: 其他用户行为诱骗
platform: Web
family: "AIPoeticComment-DataURI-SVGPhish"
sha256: d3e9144f5d9d8b9a6046ba64600c3cbe7fe30efe6b627d4bd4ec4311a30c0002
sample_date: "2025-03-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d3e9144f5d9d8b9a/d3e9144f5d9d8b9a6046ba64600c3cbe7fe30efe6b627d4bd4ec4311a30c0002.svg"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d3e9144f5d9d8b9a6046ba64600c3cbe7fe30efe6b627d4bd4ec4311a30c0002.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["SVG-DataURI-Script", "Redirect-Phishing-Stub"]
coercion_mechanisms: ["hidden-link-reveal-lure"]
evasion_techniques: ["poetic-comment-evasion", "data-uri-base64-script"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Web 2025-03 生成式英文散文注释对抗 SVG 钓鱼 bwd.svg（4 KB 随机抒情句子 XML 注释 + data: Base64 内联脚本动态注入 href 实样）

> 归属主线：`密码框诱导` | 平台：`Web` | 家族：`AIPoeticComment-DataURI-SVGPhish` | 关联事件页：[[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `d3e9144f5d9d8b9a6046ba64600c3cbe7fe30efe6b627d4bd4ec4311a30c0002` |
| **归档 SHA-256（MalwareBazaar）** | `d3e9144f5d9d8b9a6046ba64600c3cbe7fe30efe6b627d4bd4ec4311a30c0002` |
| **原始样本名 / 格式 / 体积** | `bwd.svg` / `svg` / `4,063` bytes |
| **捕获时间 / 家族标签** | `2025-03-24` / `AIPoeticComment-DataURI-SVGPhish` |
| **本地解压样本路径（永久留存）** | [d3e9144f5d9d8b9a6046ba64600c3cbe7fe30efe6b627d4bd4ec4311a30c0002.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d3e9144f5d9d8b9a/d3e9144f5d9d8b9a6046ba64600c3cbe7fe30efe6b627d4bd4ec4311a30c0002.svg) |
| **本地原始加密归档（永久留存）** | [d3e9144f5d9d8b9a6046ba64600c3cbe7fe30efe6b627d4bd4ec4311a30c0002.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d3e9144f5d9d8b9a6046ba64600c3cbe7fe30efe6b627d4bd4ec4311a30c0002.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-03-24 捕获的极具 2025–2026 反内容分类器特色的 **英文散文注释混淆 SVG 钓鱼实样 `bwd.svg`**（4,063 字节）。为干扰基于文本语义和 n-gram 的垃圾邮件过滤模型，攻击者在 SVG 标签间隙反复插入自动合成的英文叙事散文 XML 注释（`<!-- The explorer composed a beautiful painting in the desert. -->`、`<!-- The child painted a curious thought while sailing across the seas. -->`），同时把恶意重定向逻辑通过 **`<script src="data:...;base64,...">`** 嵌入 DOM（解码可见动态赋值 `vihecu.href = pecolo; vihecu.style.display = "block"` 将隐藏钓鱼链接显形并引导点击输入凭据）！

### 实测字节级取证证据
- 随机英文散文注释 + `data:` Base64 脚本解码铁证：`<!-- The explorer composed a beautiful painting in the desert. -->` + Base64 尾部解码 `vihecu.href = pecolo; vihecu.style.display = 'block'`（4,063 字节）。

## 3. 端到端诱骗与执行链条

通过自然语言散文注释稀释邮件检测模型得分 -> 受害者打开 `.svg` 触发 `data:` Base64 脚本动态释放钓鱼超链接 -> 点击跳转至高仿凭据登录页窃密。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, 3B-Agent`
- **分层检出与防御落地**：`SG` 剥离全部 XML 注释并自动解码 `<script src='data:*;base64,...'>`，凡含 `href` 动态拼装跳转与隐藏元素显形即高危告警；`page-tagger` 识别最终凭据钓鱼页。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — 用 data: Base64 内联脚本和动态注入 href 的模式可被静态命中，合成散文注释本身也是可提取的对抗特征。
- **落盘二进制精确校验**：`SHA-256 = d3e9144f5d9d8b9a6046ba64600c3cbe7fe30efe6b627d4bd4ec4311a30c0002` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d3e9144f5d9d8b9a/d3e9144f5d9d8b9a6046ba64600c3cbe7fe30efe6b627d4bd4ec4311a30c0002.svg)

**实证复核摘要**：实样是 4 KB 的 SVG 钓鱼触发链：合成散文注释用于对抗文本分析，内联 data: 脚本负责动态拼装跳转 URI。实际被盗的凭据页在远端，静态样本仅覆盖跳转逻辑层。

**本地磁盘实测证据锚点**：
- SVG 共 4,063 字节，注释为生成式英文散文（例如 “The explorer composed a beautiful painting in the desert.”）；脚本通过 data:application/ecmascript 内联 Base64 注入。
- 尾部 Base64 解码后可见 window.location.href = pecolo + merimo 与 getElementById("sahice") 的 href 赋值逻辑；样本中未出现任何真实域名。

**自查纠偏记录（较旧版报告修正项）**：
- 分类为 [密码框诱导]，但实测 urls=[]、has_pwd_input=false，样本中无登录框；解码后只是 window.location.href 跳转与显隐逻辑，属钓鱼跳板而非凭据页本体。
<!-- CLAUDE_AUDIT_END -->
