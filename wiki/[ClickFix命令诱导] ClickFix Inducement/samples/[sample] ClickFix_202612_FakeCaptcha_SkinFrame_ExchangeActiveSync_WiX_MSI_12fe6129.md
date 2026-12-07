---
title: "ClickFix 2026-12 FakeCaptcha / SkinFrame 伪装 Exchange ActiveSync Invoker 3.42MB WiX MSI 实样"
type: sample_analysis
track: ClickFix命令诱导
platform: Windows
family: "ClickFix-SkinFrame-MSI"
sha256: 12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6
first_seen: "2026-12-06"
source_pool: live_malwarebazaar
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Latrodectus接班IcedID假版权投诉与WebDAV_MSI及ClickFix加载器.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\12fe61296e87a804\\12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.zip"
attack_surface: ["Windows-MSI-Delivery", "WiX-CustomAction-Wrapper"]
coercion_mechanisms: ["clickfix-msiexec-lure"]
evasion_techniques: ["bloated-msi-wrapper", "opaque-cfb-packing"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Latrodectus接班IcedID假版权投诉与WebDAV_MSI及ClickFix加载器.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# ClickFix 2026-12 FakeCaptcha / SkinFrame 伪装 Exchange ActiveSync Invoker 3.42MB WiX MSI 实样

> **实测定位**：Wave 39 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6` |
| **原始交付文件名 / 归档** | `12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.msi` |
| **归属家族 / 赛道** | `ClickFix-SkinFrame-MSI` / **ClickFix**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-12-06`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `3,505,664` 字节 |
| **本地落盘路径（永久留存）** | [12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/12fe61296e87a804/12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.msi) |
| **本地归档路径** | [12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.zip) |
| **父级事件档案** | [[[事件] Latrodectus接班IcedID假版权投诉与WebDAV_MSI及ClickFix加载器]] |

## 2. 核心发现摘要

2026-12-06 当日最新捕获的 **`ClickFix / FakeCaptcha`** 关联 **`SkinFrame`** 3.42 MB WiX 安装包实样（`12fe6129`，同日配对多态 GUID 变种 `4ca3145c`）。不同于传统 ClickFix 直接在 `Win+R` 运行 `mshta` 或 PowerShell，本变种转向诱导执行 **`msiexec /i <URL> /q`** 直接投递伪装成微软企业邮件组件的 **`Exchange ActiveSync Invoker`** MSI 包，并借 WiX `CustomAction` 执行隐藏命令文本与参数，每次构建动态刷新 `ProductCode` GUID 规避哈希封禁。

## 3. 逆向与静态结构实证

- 企业级微软邮件组件仿冒：MSI 数据库属性显式声明 `ProductName = Exchange ActiveSync Invoker`、`ProductCode = {3F989FAF-FD7C-4AA5-BC13-E27D903...}`（同日另一份 `4ca3145c` 仅更换 GUID 为 `{BBB987FF-5F8...}`，实证逐次多态重打包）。
- WiX `CustomAction` 命令注入骨架：静态提取出 `The verb for the command` / `The command text` / `arguments` 标准命令调用表结构，说明 MSI 自身作为免弹窗壳执行内置或远程二阶段窃密体。
- ClickFix 2026 载体演进：与 Wave 36 BYOR OpenJDK `deploy.ps1`、Wave 38 macOS GitHub Dark ClickFix 及阿里 OSS ClickFix 并列，印证 2026 年底 ClickFix 二阶段正全面向“MSI + BYOR + 公有云白域”多轨分流。

## 4. 完整诱导与攻击链还原

假人机校验（FakeCaptcha）页诱导受害者按 `Win+R` 粘贴运行 `msiexec` 远程安装指令 -> 无声下载并执行 3.42 MB `Exchange ActiveSync Invoker` WiX MSI -> `CustomAction` 落地并拉起二阶段窃密/远控木马。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-ClickFix-MSI-Delivery`, `Windows-WiX-CustomAction-Exec`
- **诱导心理机制**：`fake-captcha-clickfix-msiexec-lure`, `exchange-activesync-enterprise-masquerade`
- **对抗逃逸特征**：`wix-3.4mb-bloated-msi-wrapper`, `customaction-shell-execution`, `per-build-random-productcode-guid`
- **分层落地判定**：`SG` 针对无微软官方签名的 MSI 却冒用 `Exchange ActiveSync Invoker` 产品名且含命令执行 `CustomAction` 直接标黑；`HSDR` 阻断 `Win+R` 剪贴板来源拉起的 `msiexec` 下载未知 MSI 并派生脚本/载荷进程；`page-tagger` 与 `3B-Agent` 在 FakeCaptcha 源页即实施前置阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`low`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — MSI 为不透明 CFB 复合文档（printable_ratio=0.094），ground_truth 无任何诱导 UI 文本或 URL，按铁律禁止盲标 SG。
- **落盘二进制精确校验**：`SHA-256 = 12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/12fe61296e87a804/12fe61296e87a804f989cd1e79e6561f9eee1208e0baf0e7e47c0f7793260ae6.msi)

**实证复核摘要**：该 MSI 处于不透明二进制静态边界内，实测只能确认其为体量异常的 WiX 封装安装包，MD 所述 CustomAction 执行与 ClickFix 投递链属行为推断而非字节证据；归类可保留但证据层须降级标注。

**本地磁盘实测证据锚点**：
- 3,505,664 字节、magic_hex 为 d0cf11e0 的 CFB MSI，printable_ratio=0.094、binary_string_count=1245，仅可辨识 WiX 安装器模板字符串
- ground_truth 的 urls 为空，未提取到内嵌下载地址或外部模板链接，载荷与执行链被封装在不可读流中

**自查纠偏记录（较旧版报告修正项）**：
- ui_pwd_hits 的 password/cvv 均来自 WiX 安装器 schema 字符串（ServiceInstall/StartName 等），并非真实密码输入框
- MD 声称 CustomAction 命令执行与每次构建随机 ProductCode，但 ground_truth 的 urls 为空、无可读脚本串，无法字节级证实
<!-- CLAUDE_AUDIT_END -->
