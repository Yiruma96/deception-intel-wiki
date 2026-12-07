---
title: "macOS 2026-12-06 AMOS 4.8MB 大体量加密块填充 Universal Fat 实样（b6fb9958）"
type: sample_analysis
track: 密码框诱导
platform: macOS
family: "AMOS"
sha256: b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\b6fb99589ce2ae4d\\b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.zip"
attack_surface: ["macos-macho-binary", "encrypted-payload"]
coercion_mechanisms: ["unverified-ui-lure"]
evasion_techniques: ["universal-fat-bloat", "base64-encrypted-strings"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI 假系统密码框：演示包体膨胀（Base64 填充块）不影响 UI 还原——鸿蒙侧用资源文件 Base64 填充把 HAP 撑大模拟对抗，功能面仍为 ArkUI CustomDialog 假系统密码框 + ohos.permission.INTERNET 外传，并用 CoreGraphics 等价（@ohos.graphics.drawing 截图/取屏能力）标注其潜在屏幕信息采集面。"
---
# macOS 2026-12-06 AMOS 4.8MB 大体量加密块填充 Universal Fat 实样（b6fb9958）

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558` |
| **原始交付文件名 / 归档** | `macho_b6fb99589ce2.bin` |
| **归属家族 / 赛道** | `AMOS` / **密码框诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `4,923,424` 字节 |
| **本地落盘路径（永久留存）** | [b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/b6fb99589ce2ae4d/b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.macho) |
| **本地归档路径** | [b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.zip) |
| **父级事件档案** | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 核心发现摘要

2026-12-06 当日最新捕获的 **`AMOS`** 4.81 MB `Universal Fat` Mach-O 变种（`b6fb9958`）。较 4 天前的 706 KB 紧凑版（`6cbcd5c5`）体积暴增 **6.8 倍**，二进制数据段充斥大量高熵 Base64 加密载荷块（单段 90–130 字符），用于包裹加密二阶段脚本/配置并稀释静态特征密度，代表 2026 年 12 月 macOS 窃密器最新一轮抗静态膨胀对抗。

## 3. 逆向与静态结构实证

- 高熵 Base64 密文块群聚：数据段连续排布大量定长随机 Base64 字符串（如 `+3gKEm00KF3C...`、`0OyCUFRrKbTH...`），取代明文 AppleScript 与 C2 路径，静态关键词几乎归零。
- 同周体量光谱实证：706 KB（`6cbcd5c5`）-> 4.81 MB（`b6fb9958`）-> 15.55 MB（Wave 35 `5d522023`），量化证实 AMOS 生成器支持动态密文/垃圾块膨胀。

## 4. 完整诱导与攻击链还原

由前置 ClickFix 或假工具安装镜像投递 4.8 MB 无签名双架构 Mach-O -> 内存解码 Base64 加密块恢复假密码框与窃密清单 -> 劫持 macOS 钥匙串、浏览器会话与加密钱包。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-Native-MachO-Infostealer`, `macOS-Fake-System-Password-Dialog`
- **诱导心理机制**：`staged-macos-stealer-payload`
- **对抗逃逸特征**：`universal-fat-4.8mb-bloat`, `embedded-base64-encrypted-blobs`, `unsigned-macho`
- **分层落地判定**：`SG` 针对无签名 Universal Fat Mach-O 出现超高密度 Base64 加密块与高段熵特征预警；`HSDR` 在内存解码后发起 `osascript` 密码框、`dscl` 验密与敏感目录遍历时无视静态膨胀直接阻断；`3B-Agent` 兜底定性。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 全部字符串均为 base64 加密块且 printable_ratio 仅 0.001，静态侧没有任何可验证的 UI 或行为明文，不具备可验证的 SG 语义，禁止盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b6fb99589ce2ae4d/b6fb99589ce2ae4df5c43fc238cf6c5ab48bac8c12d33ded04f96fe6e198d558.macho)

**实证复核摘要**：实测为 4.92MB Universal Fat Mach-O，字符串层完全被 base64 加密块填充，属静态不透明样本；在可见 ground_truth 中未能核验任何假密码弹窗证据，因此只能按后台窃密与投递器的口径重新归类，并保留静态边界说明。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 与 MD 一致，magic 为 0xcafebabe（Universal Fat），printable_ratio 仅 0.001
- 17,053 条字符串抽样均为加密 base64 块（如 uWat/71d5uGq/g5VS3iRyDnnraeKSMfT7NF2JBASHDh7ok+reL3nHb0+bBc7FKzTk18rL），无明文 URL 与 UI 文案

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称属「macOS 假系统密码弹窗」赛道，但 ground_truth 仅见 base64 加密字符串块，未见 ui_pwd_hits 或 URL 明文，UI 语义在静态侧不可验证
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI 假系统密码框：演示包体膨胀（Base64 填充块）不影响 UI 还原——鸿蒙侧用资源文件 Base64 填充把 HAP 撑大模拟对抗，功能面仍为 ArkUI CustomDialog 假系统密码框 + ohos.permission.INTERNET 外传，并用 CoreGraphics 等价（@ohos.graphics.drawing 截图/取屏能力）标注其潜在屏幕信息采集面。
- **界面诱骗规格（UI 复现要素）**：窗口载体：[同族参考] AMOS 标准隐藏密码框（osascript display dialog … hidden answer / NSAlert+NSSecureTextField）；[实测字节] 本期 binary 完全不可读——api_symbols、objc_methods、high_value_strings、urls 全空，仅剩 code_sig 与框架名，故无任何逐字文案。建议按家族通用版式复刻：图标借「系统设置」，标题「需要您的密码以继续」，正文「macOS 需要验证您的身份以完成更新」，隐藏回显输入框，「好」为默认按钮、「取消」置次位；文案全部 [同族参考]，须以沙箱动态抓取的真实字符串替换后方可定稿。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): 4,923,424 B Universal Fat（x86_64+arm64），2026-12-06 由 live MalwareBazaar 捕获；4.8MB 中大量 Base64 填充块用于体积膨胀与静态对抗，真实载荷藏于加密/填充区。
- Step 2 (身份伪装/绕过): 唯一身份线索为 ad-hoc 签名 signing_id=watchdafd3（自签随机标识，无证书链、entitlements 为空），可被 Gatekeeper 拦截但用户右键「仍要打开」即可放行。
- Step 3 (诱骗界面与交互): [同族动态行为参考·AMOS] 运行即弹隐藏回显系统密码框索取登录密码；[实测字节] 无 UI 明文字符串可佐证逐字内容。
- Step 4 (关键系统API/命令调用): [实测字节] 仅读出 frameworks=[CoreGraphics] 与空导入表，无法静态定位 osascript/sudo 调用点；[同族参考] 家族链路为 osascript 弹框→管道喂密码→security/dscl/浏览器目录收集，CoreGraphics 链接暗示屏幕/图形上下文相关辅助能力。
- Step 5 (窃密/持久化/外传): [同族动态行为参考] 凭据与浏览器数据打包 HTTPS 外传（C2 或 Telegram Bot），并按 AMOS 2025 线投放 LaunchAgent 持久化；本期静态无 URL/域名可提取。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- code_sig：signed=true、adhoc=true、signing_id=watchdafd3、entitlements=[]、certs=[]（自签无证书链）
- Mach-O：archs=[x86_64, arm64]，size=4,923,424 B，ncmds=18，frameworks=[CoreGraphics]
- LC_SYMTAB sym_count=75，但 api_symbols=[]、objc_classes=[]、objc_methods=[]（导入符号被剥离/加密）
- high_value_strings=[]、urls=[]、decrypted=[]（无任何静态明文或可解密脚本）

> **静态 vs 动态边界诚实声明**：静态侧仅能读出 ad-hoc 签名 watchdafd3、CoreGraphics 链接与 75 条符号计数，导入表与字符串区被 Base64 填充块遮蔽/加密，UI 文案与 C2 完全不可读，故按方案 A 以 AMOS 家族弹假系统密码框的已知行为归位「密码框诱导」，动态链路全部标注 [同族动态行为参考]。
<!-- HARMONYOS_REPRO_END -->
