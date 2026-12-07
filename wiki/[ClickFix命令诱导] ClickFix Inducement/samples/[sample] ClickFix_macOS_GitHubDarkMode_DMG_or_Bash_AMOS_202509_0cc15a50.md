---
title: "ClickFix 2025-09 macOS 高仿 GitHub 暗黑下载页（DMG 与一键复制 Base64 Bash 双轨投递 AMOS 实样）"
type: sample_analysis
track: ClickFix命令诱导
platform: macOS
family: "AmosStealer-ClickFix"
sha256: 0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7
first_seen: "2025-09-08"
source_pool: live_malwarebazaar
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0cc15a5078a17228\\0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7.htm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7.zip"
attack_surface: ["fake_github_page", "macos_terminal_lure"]
coercion_mechanisms: ["github_developer_trust", "dmg_or_bash_choice"]
evasion_techniques: ["legitimate_docs_footer", "clipboard_api_fallback"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent"]
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# ClickFix 2025-09 macOS 高仿 GitHub 暗黑下载页（DMG 与一键复制 Base64 Bash 双轨投递 AMOS 实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7` |
| **原始交付文件名 / 归档** | `Download for macOS — DMG or via bash.htm` |
| **归属家族 / 赛道** | `AmosStealer-ClickFix` / **ClickFix**（`macOS`） |
| **首次捕获 / 归档日期** | `2025-09-08`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `9,418` 字节 |
| **本地落盘路径（永久留存）** | [0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7.htm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0cc15a5078a17228/0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7.htm) |
| **本地归档路径** | [0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7.zip) |
| **父级事件档案** | [[[事件] Atomic macOS Stealer（AMOS）假破解与Terminal粘贴绕过Gatekeeper窃密]] |

## 2. 核心发现摘要

2025-09-08 捕获的 **macOS 专属 GitHub 暗黑风格 ClickFix 着陆页** `Download for macOS — DMG or via bash.htm`（9 KB，`AmosStealer` 关联实样）。页面像素级复刻 GitHub 暗色配色（`#0d1117`/`#161b22`/`#c9d1d9`）并在页脚直链官方 `docs.github.com` 隐私政策增强权威感，向开发者提供“下载 DMG（`eetrailer[.]com/get.php?call=gitzap`）”或“点击 `📋 Copy` 复制终端一键安装命令”双选项，其中一键复制内容内嵌 Base64 编码的恶意脚本地址 **`hxxps://bonoud[.]com/get1/install[.]sh`**。

## 3. 逆向与静态结构实证

- 高仿真 GitHub 开发者视觉伪装：精准复刻 GitHub Dark Dimmed CSS 变量体系并嵌入真实 `docs.github.com/en` 官方政策外链，专为麻痹具备安全意识的 macOS 开发者设计。
- 双轨转化与 Base64 遮蔽：既通过 `eetrailer[.]com/get[.]php?call=gitzap` / `gitzap_s` 提供 DMG 分发，又通过 `navigator.clipboard.writeText`（兼容 `execCommand("copy")`）与 `✓ Copied` 动效将包裹 Base64 编码地址（解码为 `hxxps://bonoud[.]com/get1/install[.]sh`）的终端拉取指令写入剪贴板，规避肉眼直观看到陌生域名。
- macOS ClickFix 核心样本价值：直接连接“Web 端 ClickFix 剪贴板投毒”与“macOS 端 `Terminal` 粘贴绕过 Gatekeeper + `osascript` 假密码框”两大核心赛道。

## 4. 完整诱导与攻击链还原

开发者经搜索引擎或 GitHub 假仓库跳入暗黑下载页 -> 选择看似更极客快捷的“via bash”点击 `📋 Copy` -> 切至 macOS 终端粘贴回车 -> 自动解码 `bonoud[.]com/get1/install[.]sh` 拉取并无文件执行 `AmosStealer` 窃密链。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-macOS-ClickFix-Clipboard`, `Web-GitHub-UI-Impersonation`
- **诱导心理机制**：`github-dark-theme-developer-trust`, `dual-dmg-or-terminal-choice-illusion`, `one-click-copy-button-feedback`
- **对抗逃逸特征**：`base64-encoded-curl-url-in-command`, `legitimate-github-docs-footer-links`, `clipboard-api-with-execcommand-fallback`
- **分层落地判定**：`SG` 与 `page-tagger` 在非 `github.com` 域名渲染 GitHub 暗黑 UI 且复制按钮写入含 `base64 -d` + `curl` 的剪贴板命令时立即拦截；`HSDR` 在 macOS 终端粘贴执行刚由浏览器写入剪贴板的解码拉取指令时强制弹窗熔断；`3B-Agent` 识别“假 GitHub 域名 + 双轨 DMG/Bash 投递 + Base64 隐藏源域”完成跨端拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, HSDR, 3B-Agent` — GT 仅见 #cmd 输入框与复制按钮，命令值未展开，SG 无法据实认定；页面伪装与终端粘贴行为层可解。
- **落盘二进制精确校验**：`SHA-256 = 0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0cc15a5078a17228/0cc15a5078a1722888a43d709b1311ac1367c140e6f7e76ce1c59c71d68352d7.htm)

**实证复核摘要**：9.4 KB 全可读 HTML 仿 GitHub 暗色下载页，GT 证实 DMG/bash 双轨话术与剪贴板复制逻辑；命令内容与 AMOS 载荷未在 GT 中展开，载荷归属应限于父事件上下文。

**本地磁盘实测证据锚点**：
- 9,418 字节 HTML 标题为 Download for macOS — DMG or via bash，含 #cmd 输入框及 navigator.clipboard.writeText 复制按钮（execCommand 回退）。
- 页脚链接指向 hxxps://docs[.]github[.]com 合法文档，以增强下载页可信度。

**自查纠偏记录（较旧版报告修正项）**：
- GT 未呈现 DMG 下载链接、Base64 curl 命令或 AMOS 载荷，MD 的 AMOS 归属仅能视为父事件上下文。
- MD 将 SG 列为可解层，但 GT 未展开命令内容，该层依据不足。
<!-- CLAUDE_AUDIT_END -->
