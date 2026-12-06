---
title: "macOS MSTeamsUpdate.scpt（2025-11 UTF-16LE 与 127 行空白视口推挤脚本编辑器欺骗实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "macOS"
family: "MSTeamsUpdate-AppleScript-Loader"
sha256: "d9e50d12d6ea10ec1a8d4d8a7dc205ab2d6209b6ec432967eb14ccba28925495"
archive_sha256: "850fcc039311e885bd81e0b5891f64d70ce46f568446d558083e9748edfa29bd"
first_seen: "2025-11-20"
source_pool: "local_malwarebazaar_mac"
parent_event: "[事件] AMOS窃密家族利用applescript协议深链唤醒脚本编辑器绕过macOS Tahoe 26.4终端粘贴警告案.md"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d9e50d12d6ea10ec\MSTeamsUpdate.scpt"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\d9e50d12d6ea10ec1a8d4d8a7dc205ab2d6209b6ec432967eb14ccba28925495.zip"
attack_surface: ["macOS-ScriptEditor-Social-Engineering", "macOS-AppleScript-Remote-Stage"]
coercion_mechanisms: ["fake-sdk-update-lure", "viewport-pushdown-hiding", "one-click-run-button-coaching"]
evasion_techniques: ["utf16le-bom-encoding", "127-blank-line-offscreen-payload", "legitimate-microsoft-docs-decoy", "curl-insecure-tls-in-memory-run-script"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# macOS MSTeamsUpdate.scpt（2025-11 UTF-16LE 与 127 行空白视口推挤脚本编辑器欺骗实样）

> **实测定位**：Wave 37 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `d9e50d12d6ea10ec1a8d4d8a7dc205ab2d6209b6ec432967eb14ccba28925495` |
| **原始交付文件名 / 归档** | `MSTeamsUpdate.scpt` |
| **归属家族 / 赛道** | `MSTeamsUpdate-AppleScript-Loader` / **高危权限诱导**（`macOS`） |
| **首次捕获 / 归档日期** | `2025-11-20`（来源：`local_malwarebazaar_mac`） |
| **实测样本大小** | `2,228` 字节 |
| **本地落盘路径（永久留存）** | [MSTeamsUpdate.scpt](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d9e50d12d6ea10ec/MSTeamsUpdate.scpt) |
| **本地归档路径** | [d9e50d12d6ea10ec1a8d4d8a7dc205ab2d6209b6ec432967eb14ccba28925495.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/d9e50d12d6ea10ec1a8d4d8a7dc205ab2d6209b6ec432967eb14ccba28925495.zip) |
| **父级事件档案** | [[[事件] AMOS窃密家族利用applescript协议深链唤醒脚本编辑器绕过macOS Tahoe 26.4终端粘贴警告案]] |

## 2. 核心发现摘要

2025-11-20 在野捕获的 `MSTeamsUpdate.scpt`（2,450 字节，UTF-16LE BOM `FF FE` 编码），呈现与 Android `SharkBot` 高度同构的**跨平台视口推挤（Viewport Push-Down）**欺骗：前 16 行在 macOS 脚本编辑器可视区呈现带 emoji 的微软 Teams SDK 更新公告（提示点击 ▶️ 启动按钮）并调用 `open -g` 打开官方 `learn.microsoft.com` 文档作为掩护，随后连续插入 **127 行空白行**将真正的远程载荷拉取与内存执行指令推至默认窗口视口之外。

## 3. 逆向与静态结构实证

- 文件头魔数：`fffe230023002300`（UTF-16LE BOM + `###`），纯 ASCII 正则与弱编码静态规则易直接漏扫（本轮初扫 ASCII 命中为空，UTF-16 解码后全文清晰可见）。
- 顶部掩护逻辑（第 1–16 行）：引导受害者按 `▶️ start button`，执行 `do shell script "open -g " & quoted form of "hxxps://learn[.]microsoft[.]com/en-us/microsoftteams/platform/whats-new"` 制造官方更新假象。
- 视口推挤（第 17–143 行）：连续 127 个空行把恶意逻辑推离 Script Editor 默认首屏，即便技术背景开发者快速扫视首屏也会误判为无害文档跳转脚本。
- 屏外远程投递（第 144–146 行）：向 `hxxps://support[.]teams-live[.]org/087636/check` 发起忽略证书校验的远程拉取并直接以 `run script sc` 在脚本解释器内存执行二阶段代码。

## 4. 完整诱导与攻击链还原

社工投递伪装 Teams SDK 更新的 `.scpt` -> 受害者双击在 macOS Script Editor 打开 -> 首屏仅见官方升级文案与 `learn.microsoft.com` 合法链接 -> 点击 ▶️ 运行 -> 后台先静默打开官方网页转移注意力，再拉取 `support[.]teams-live[.]org` 二阶段 AppleScript 无文件执行。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`macOS-ScriptEditor-Social-Engineering`, `macOS-AppleScript-Remote-Stage`
- **诱导心理机制**：`fake-sdk-update-lure`, `viewport-pushdown-hiding`, `one-click-run-button-coaching`
- **对抗逃逸特征**：`utf16le-bom-encoding`, `127-blank-line-offscreen-payload`, `legitimate-microsoft-docs-decoy`, `curl-insecure-tls-in-memory-run-script`
- **分层落地判定**：`SG` 针对 AppleScript/JXA 强制执行 UTF-16LE/UTF-8 统一归一化解码并识别 `curl ... | run script` 组合与高空行密度异常（>40 行连续空行）；`HSDR` 在 `osascript`/Script Editor 派生 `curl -k` 访问仿冒域 `teams-live[.]org` 时高危拦截；`page-tagger` 对 Script Editor 窗口内含“点击播放按钮更新”话术与外部下载来源（Quarantine）联合打标；`3B-Agent` 综合“首屏合法官方链接 + 屏外隐匿远程加载”的反差判定为高置信度开发者定向欺骗。
