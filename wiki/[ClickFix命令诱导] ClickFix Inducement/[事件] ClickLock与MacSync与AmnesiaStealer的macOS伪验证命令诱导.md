# [事件] ClickLock / MacSync / AmnesiaStealer 的 macOS ClickFix 与 TCC 诱骗

* **攻击类型**：ClickFix 命令诱导（伪造人机验证 / 假文档 / 假 TCC 弹窗）
* **活跃时间与地区**：2025–2026 · 欧洲、北美及全球 macOS
* **涉事软件与样本**：**ClickLock Stealer**（`script.sh`）；**MacSync Stealer & RAT**（AMOS 谱系，`claude.ai/share` 投放广告）；**AmnesiaStealer**（本库已下载剖析 Mach-O 样本 `de5748aac4a4`）；**Banshee Stealer**

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 伪造人机验证 / 开源下载页诱粘命令** | ClickLock 伪造 Cloudflare 人机验证；MacSync 借投放广告的真实 `claude.ai/share` 页面（伪装 `Apple Support`）；AmnesiaStealer 伪造 GitHub `"Download for macOS"`（附 `"Verified Publisher"` 徽章），诱导打开 macOS Terminal 粘贴执行 `curl ... \| zsh` 天然绕过 Gatekeeper | **【伪装安全验证 / 官方安装指引】**<br>ClickLock 终端假进度条：「CLOUDFLARE CAPTCHA ACCESS CONTROL」「Verifying you are not a bot」「Access granted. Verification complete.」<br>AmnesiaStealer：「Enter your device password and confirm the installation.」 |
| **2. 死循环密码框与 210ms 锁屏逼迫** | 后台持续强杀通知中心屏蔽告警；弹出 `osascript` 仿系统密码框并用 `dscl . authonly` 校验真实开机密码；ClickLock 在用户点取消后写 LaunchAgent，下次登录以每 **210 毫秒**强杀 Finder/Dock/浏览器/终端强迫输密码 | **【系统设置更新恐吓】**<br>MacSync：「You should update the settings to launch the application」<br>Banshee：「Installer wants to make changes. Enter your password to allow this.」 |
| **3. 伪装系统名称骗取 TCC 录屏与完全磁盘访问** | 探测 Cookies/Messages 目录直跳系统设置 FDA 面板诱导勾选 Terminal；MacSync 释放名为 `"Screen Recording"` 的自签名助手调用 `CGRequestScreenCaptureAccess()`，使系统 TCC 弹窗显示 `"'Screen Recording' would like to record this computer's screen."`；随后篡改本地 Ledger/Trezor 钱包弹出 24 词助记词钓鱼页 | **【伪装系统权限提示】**<br>MacSync 对话框：「Full Disk Access required!」「Please allow access and reopen the Terminal」 |

### 汇聚信源与样本
* [Huntress: Reverse Engineering MacSync Stealer and RAT (2026-07-29)](https://www.huntress.com/blog/macsync-stealer-rat-reverse-engineering)
* [Group-IB: ClickLock Stealer - Paste Once, Lose Everything (2026-07-16)](https://www.group-ib.com/blog/clicklock-stealer-macos-malware/)
* [Jamf Threat Labs: AmnesiaStealer macOS ClickFix (2026-08-13)](https://www.jamf.com/blog/amnesia-stealer-macos-infostealer-clickfix/)
* [Check Point: Banshee macOS Stealer (2025-01-09)](https://research.checkpoint.com/2025/banshee-macos-stealer-that-stole-code-from-macos-xprotect/)
* 关联样本剖析：`wiki/[样本逆向报告] Sample Analysis/[sample] UnknownFamily__de5748aa.md`（AmnesiaStealer）及 `[sample] macOS五类诱骗行为样本分析与鸿蒙PC迁移指南.md`
