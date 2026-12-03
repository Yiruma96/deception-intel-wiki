# [事件] 搜索广告寄生 claude.ai 共享对话页与伪 ChatGPT 桌面版投递 FakeAgent / Odyssey 木马

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2025–2026 · 全球 Windows 与 macOS 用户
* **涉事软件与样本**：被滥用的官方合法域名共享页 `claude.ai/share/<uuid>` 与 `claude.ai/public/artifacts/<uuid>`、仿冒站 `openew.app` / `elevenlebs.io`，以及载荷 `FakeAgent`（恶意 `libcef.dll` `26bae4d7012bf59847ab4036a065419c3d4ca47e020479f55b3b2c6d82c28869` + `SectopRAT` `1fe3646d27d286db8123297e06ae7badf3e26f352a04f91b6d82c28869a91664`）与 `Odyssey Stealer`（`Chat_GPT.exe` `c9e0e6985dca3a179c9bdea4e7b38f7dc57fe00ecedc2fd634256fc53bf2de2d` / `ChatGpt.dmg` `c0919e1999eaee67e67aeda0287722775afb04e9a9a0f727928b4d11265fb70b`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 攻击者在真实的 `claude.ai` 创建公开共享对话或交互式 Artifact 页面，直接用该合法高信誉域名通过 Google / Bing 搜索广告审核置顶（因为落地页确系 `claude.ai` 官方真域名，传统信誉拦截完全失效），或利用 AI 品牌拼写错误域名（`elevenlebs.io`、`cloude.ai`）截流。 | **【寄生真 claude.ai 域名的伪苹果官方支持标题】**<br>「Shared by Apple Support」—「Running Claude Code on Mac」 / 「Clearing disk space on macOS」 |
| **2. 诱导进入/下载** | macOS 共享对话页内以官方技术排障口吻诱导复制单行终端安装脚本；Windows Artifact 页则在真 `claude.ai` 画布内绘制高仿「CLAUDE DESKTOP APP」大号下载按钮外跳拉取白加黑安装包。 | **【寄生画布内伪官方客户端按钮】**<br>「CLAUDE DESKTOP APP」→「Download」 |
| **3. 端内强迫交互** | macOS 端执行终端脚本或运行仿冒 `ChatGpt.dmg` 后，循环弹出伪造系统锁屏密码框直至校验通过本机开机密码；Windows `FakeAgent` 则检测独立显卡显存（大于 1GB 方在 GPU 着色器内解密载荷）绕过云沙箱。 | **【macOS 伪造锁屏密码框原话】**<br>「Please enter device password to continue」 |
| **4. 盗刷/收割** | `Odyssey Stealer` 窃取 macOS 钥匙串并用木马直接覆盖正版 `Ledger Live` 与 `Trezor Suite`；Windows 端静默驻留 `SectopRAT` 远控。 | — |

### 汇聚信源与样本
* [Malwarebytes: Fake ChatGPT download site openew.app infects Windows and Mac users with Odyssey Stealer (2026-05)](https://www.malwarebytes.com/blog/threat-intel/2026/05/fake-chatgpt-download-site-infects-windows-and-mac-users-with-malware)
* [Trend Micro: claude.ai Shared Chat Abused in Malvertising Delivering MacSync Stealer (2026-06)](https://www.trendmicro.com/en_us/research/26/f/claudeai-shared-chat-abused-in-malvertising.html)
* [Huntress: FakeAgent — Claude Desktop Malvertising via Public Artifacts Ends in .NET RAT (2026-07)](https://www.huntress.com/blog/fakeagent-claude-desktop-malvertising-ends-in-dotnet-rat)
* [Island Security Research: TypoPrompting — From AI Domain Typos to ClickFix Malware (2026-11)](https://www.island.io/blog/typoprompting-from-ai-typos-to-malware)
