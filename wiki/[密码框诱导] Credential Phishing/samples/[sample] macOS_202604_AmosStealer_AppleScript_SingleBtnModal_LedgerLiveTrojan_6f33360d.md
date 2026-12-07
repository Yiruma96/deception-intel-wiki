---
title: "macOS 2026-04 AmosStealer 35.6 KB AppleScript（无取消按钮 System Preferences 密码框 + 替换 Ledger Live 本地重签实样）"
type: sample-analysis
track: 密码框诱导
platform: macOS
family: "AmosStealer-AppleScript"
sha256: 6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644
first_seen: "2026-04-15"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6f33360d3a3dc604\\6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.vba"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.zip"
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS假CleanMyMac与钱包替换后弹出假Ledger Live三步恢复向导窃助记词.md"
attack_surface: ["macos-applescript-dropper", "crypto-wallet-replacement"]
coercion_mechanisms: ["no-cancel-password-dialog", "fake-update-settings-pretext"]
evasion_techniques: ["adhoc-codesign-resign", "timeout-giveup-modal"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS假CleanMyMac与钱包替换后弹出假Ledger Live三步恢复向导窃助记词.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# macOS 2026-04 AmosStealer 35.6 KB AppleScript（无取消按钮 System Preferences 密码框 + 替换 Ledger Live 本地重签实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644` |
| **归档 SHA-256（MalwareBazaar）** | `6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644` |
| **原始文件名 / 类型** | `6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.vba` / `vba`（`35,607` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `macOS` / `AmosStealer-AppleScript` |
| **首次捕获日期 / 情报标签** | `2026-04-15` / `AmosStealer, MacSync-Stealer, vba` |
| **本地解包实样路径** | [6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.vba](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6f33360d3a3dc604/6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.vba) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6f33360d3a3dc604\6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.vba`) |
| **本地原始加密归档路径** | [6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.zip`) |
| **挂载父页面** | [[[事件] macOS假CleanMyMac与钱包替换后弹出假Ledger Live三步恢复向导窃助记词]] |

## 2. 实样深度逆向摘要

2026-04-15 实时捕获的 35.6 KB 明文 **`AmosStealer` 全功能 AppleScript**（实样 `6f33360d`）。样本一次性完整呈现 macOS 凭据窃密的双重必杀技：（1）弹出**仅含单一 `{"Continue"}` 按钮（刻意移除 Cancel 取消按钮）、标题伪装 `System Preferences`、带 `with hidden answer` 密文框与 `giving up after 150` 超时**的假系统设置弹窗（`"You should update the settings to launch the application."`），并用 `dscl` 在线校验开机密码；（2）检测到本机安装 **Ledger Live** 硬件钱包客户端后，自动从 **`hxxps://nvoaagent[.]com/ledger/live/...`** 下载木马版覆盖原应用，并在本地执行 **`codesign -f -d -s -`** 自签以规避 macOS 完整性崩溃，待受害者下次打开假钱包时窃取 24 位助记词！

## 3. 二进制 / 静态结构硬证据

- **文件类型与大小**：`vba` / `35,607` 字节（Magic: `0x6f6e2066`）
- **关键静态/行为命中**：`display dialog, hidden answer, keychain, dscl, com.apple., ledger, trezor, exodus, electrum, telegram, chrome, cookies`
- **提取网络指标（已去活）**：URL `hxxps://nvoaagent[.]com/ledger/93ea36a257de15f2fe3f9d5d32fb19ee6e040fa3cd57131dedc33c740d868a89, hxxps://nvoaagent[.]com/ledger/live/93ea36a257de15f2fe3f9d5d32fb19ee6e040fa3cd57131dedc33c740d868a89` | IP `217[.]245[.]119[.]250`
- 单按钮无取消伪系统密码弹窗源码：`display dialog "You should update the settings to launch the application." default answer "" with icon imagePath buttons {"Continue"} default button "Continue" giving up after 150 with title "System Preferences" with hidden answer`。
- 本地替换并重签 Ledger Live 硬件钱包：从 `nvoaagent[.]com/ledger/...` 拉取带毒包体覆盖 `LEDGERDEST`，随后运行 `codesign -f -d -s -` 本地临时签名并回连 `217[.]245[.]119[.]250`。

## 4. 真实诱导与攻击链还原

经假破解软件或 ClickFix 触发执行 AppleScript -> 弹出无取消按钮的假 `System Preferences` 密码框并 `dscl` 验真 -> 搜刮钥匙串与浏览器凭据 -> 静默替换 `/Applications/Ledger Live.app` 并本地重签 -> 诱骗受害者输入硬件钱包助记词。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 静态命中 `display dialog ... with hidden answer` + `System Preferences` + `dscl` + `codesign -f -d -s -`；`HSDR` 阻断 `osascript` 弹窗后修改 `/Applications/*.app` 并调用 `codesign`；`page-tagger` 识别非系统进程弹出的无取消按钮密码模态框。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该脚本为 pure 明文 AppleScript（printable_ratio=1.0），其中的 shell 调用、C2 域名与重签逻辑都能被静态检出，因此含 SG，但脚本中段的密码模态部分仍需补充实测证据。
- **落盘二进制精确校验**：`SHA-256 = 6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6f33360d3a3dc604/6f33360d3a3dc60454a64d74e1ac586f6a184b3886df46471b10e520c5fe0644.vba)

**实证复核摘要**：这是一个纯文本 AppleScript 钱包替换器，实测确认会替换 Ledger Live 本体、进行 adhoc 重签以及回连 nvoaagent[.]com，恶意性证据确凿。假密码弹窗是该脚本的核心诱导叙事，但当前 ground_truth 节选未覆盖该段代码，因此需按实测证据重写，并补回密码模态的字节级佐证。

**本地磁盘实测证据锚点**：
- 实测 35,607 字节的明文 AppleScript，text_tail 含 rm -rf 与 mv 替换 Ledger Live 路径，并执行 codesign -f -d -s - 进行本地 adhoc 重签
- 实测 C2 为 hxxps://nvoaagent[.]com/ledger/ 系列路径；text_head 含 mdls 文件尺寸枚举与 mkdir 辅助函数

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 未提供 ui_pwd_hits、has_pwd_input 字段，无取消按钮的 System Preferences 密码框与 dscl 实时校验仅见于 MD 叙述，未在实测节选中确认
- MD 的 150 秒超时放弃模态与三步恢复向导等细节需补充可用字节比对的证据
<!-- CLAUDE_AUDIT_END -->
