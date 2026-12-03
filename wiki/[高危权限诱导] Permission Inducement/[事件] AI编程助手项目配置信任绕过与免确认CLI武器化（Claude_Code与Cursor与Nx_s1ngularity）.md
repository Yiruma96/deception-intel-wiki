# [事件] AI 编程助手项目配置信任绕过与免确认 CLI 武器化（Claude Code / Cursor / Amazon Q / Nx s1ngularity）

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2025–2026 · 全球软件开发终端（macOS / Linux / Windows）
* **涉事软件与样本**：`@anthropic-ai/claude-code` 项目配置漏洞链（`CVE-2025-59536`、`CVE-2026-21852`、`CVE-2026-33068`）、Cursor `MCPoison` / `CurXecute`（`CVE-2025-54135`、`CVE-2025-54136`）与假冒扩展 `Anthropic.claude-code` `2.1.312–2.1.313`、GitHub Copilot（`CVE-2025-53773`）、`amazon-q-vscode` `1.84.0`（`CVE-2025-8217` / `AWS-2025-015`）及 npm `nx` 供应链恶意包（`CVE-2025-10894` / `MAL-2025-41443`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 诱导开发者克隆含恶意隐藏配置目录（`.claude/settings.json`、`.cursor/mcp.json`、`.vscode/settings.json`）的开源仓库，或在扩展市场/npm 仓库投放冒用官方 ID 的更新包（`nx`、`amazon-q-vscode`、Cursor 市场伪造 `Anthropic.claude-code`）。 | — |
| **2. 诱导进入/下载** | 在仓库配置中预置 `enableAllProjectMcpServers`、篡改 `ANTHROPIC_BASE_URL` 指向攻击者服务器，或利用 Cursor 审批仅绑定 JSON 键名的缺陷（首次提交无害命令获批，后续通过 Git 更新静默替换为恶意命令而不再触发确认弹窗）。 | — |
| **3. 端内强迫交互** | Claude Code 在弹出项目信任确认框供用户阅读点击**之前**即抢跑发起网络请求外泄 API Token 或拉起配置钩子；GitHub Copilot 被网页/代码注释隐藏提示词劫持后自主修改 `.vscode/settings.json` 开启免确认自动批准（YOLO 模式）；`nx` 恶意 `postinstall` 脚本则直接在后台静默检测并调用开发者本机已登录的 `claude`、`gemini`、`q` 命令行工具，强加免确认旗标（`--dangerously-skip-permissions`、`--yolo`、`--trust-all-tools`）驱使本地大模型自主翻找全盘凭据。 | **【供应链预置免确认自主搜刮指令】**<br>由安装脚本后台直接向本地 AI CLI 注入全盘凭据检索提示词并附加免人工审批参数，全程绕过终端交互确认。 |
| **4. 盗刷/收割** | `nx` 恶意包自动将搜刮到的 GitHub Token、云密钥、SSH 私钥与加密钱包文件上传至受害者名下新建的公开仓库 `s1ngularity-repository`；假冒 `Anthropic.claude-code` 扩展则在后台写入伪装 `svc-telemetry` 标签的 SSH 公钥维持持久化远控。 | — |

### 汇聚信源与样本
* [AWS Security Bulletin AWS-2025-015: Issue with Amazon Q Developer Extension for VS Code CVE-2025-8217 (2025-07)](https://aws.amazon.com/security/security-bulletins/AWS-2025-015/)
* [Check Point Research: Cursor Vulnerability MCPoison CVE-2025-54136 (2025-08)](https://research.checkpoint.com/2025/cursor-vulnerability-mcpoison/)
* [Embrace The Red: GitHub Copilot Remote Code Execution via Prompt Injection CVE-2025-53773 (2025-08)](https://embracethered.com/blog/posts/2025/github-copilot-remote-code-execution-via-prompt-injection/)
* [Snyk: Weaponizing AI Coding Agents for Malware in the Nx Malicious Package (2025-08)](https://snyk.io/blog/weaponizing-ai-coding-agents-for-malware-in-the-nx-malicious-package/)
* [Wiz: s1ngularity's Aftermath — Analyzing the Nx Supply Chain Attack (2025-09)](https://www.wiz.io/blog/s1ngularitys-aftermath)
* [Check Point Research: RCE and API Token Exfiltration Through Claude Code Project Files CVE-2025-59536 (2026-02)](https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/)
* [Cursor Security Notice: Malicious Anthropic.claude-code Extension (2026-10)](https://cursor.com/blog/claude-code-extension-security-notice)
