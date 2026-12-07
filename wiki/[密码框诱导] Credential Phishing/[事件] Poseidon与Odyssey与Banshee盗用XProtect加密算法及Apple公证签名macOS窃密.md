# [事件] Poseidon / Odyssey 与 Banshee 盗用 XProtect 算法及 Apple 公证签名 macOS 窃密

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2024–2026 · 全球 macOS 用户（`Poseidon` 更名为 `Odyssey` 活跃至 2026 年 5 月；`Banshee` 盗用苹果 XProtect 加密算法）
* **涉事软件与样本**：`Banshee`（伪装 `Telegram.dmg`、`TradingView.dmg`，SHA-256 `ce371a92e905d12cb16b5c273429ae91d6ff5485dda04bfedf002d2006856038`）、`Odyssey`（具备有效 Apple Developer ID 公证签名 `dec750b9d596b14aeab1ed6f6d6d370022443ceceb127e7d2468b903c2d9477a`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | `Odyssey` 经仿冒 Microsoft Teams、Cloudflare 验证页的 ClickFix 诱饵诱导粘贴终端命令；`Banshee` 则借假破解软件站与 GitHub 仓库定向下发 `.dmg`。 | — |
| **2. 诱导进入/下载** | `Odyssey` 部分样本竟带有**合法 Apple Developer ID 签名与苹果公证**直接绕过 Gatekeeper；`Banshee` 则盗用苹果自家 `XProtect` 字符串加密算法规避查杀。 | — |
| **3. 端内强迫交互** | 调用 `osascript` 弹出高仿「System Preferences」密码框，并用系统命令 `dscl /Local/Default -authonly` **实时校验密码真伪**；窃密完毕后刻意弹出假「系统不兼容报错」掩盖痕迹。 | **【假系统偏好设置密码框 + 假不兼容报错掩护原文】**<br>密码框：「To launch the application, you need to update the system settings. Please enter your password.」<br>事后假报错：「This system does not support running this application.」 |
| **4. 盗刷/收割** | 窃取 Keychain、200+ 浏览器钱包扩展与 18+ 桌面钱包，并通过 LaunchDaemon 持久化替换正版 `Ledger Live` / `Trezor Suite`。 | — |

### 汇聚信源与样本
* [Check Point Research: Banshee — The macOS Stealer That Stole Code From XProtect (2025)](https://research.checkpoint.com/2025/banshee-macos-stealer-that-stole-code-from-macos-xprotect/)
* [Jamf Threat Labs: Signed and Stealing — Uncovering Apple-Notarized Odyssey Infostealer](https://www.jamf.com/blog/signed-and-stealing-uncovering-new-insights-on-odyssey-infostealer/)
* [CloudSEK: Threat Actors Impersonate Microsoft Teams to Deliver Odyssey via ClickFix](https://www.cloudsek.com/blog/threat-actors-impersonate-microsoft-teams-to-deliver-odyssey-macos-stealer-via-clickfix)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_202612_PoseidonStealer_DayNote_ValidAppleDevID_OsmanAstur_SignedMachO_f4cc6504|macOS 2026-12-06 Poseidon Stealer 携带有效苹果开发者签名（Developer ID Application: OSMAN ASTUR (8T6UCTT38A)）伪装笔记应用 studio.daynote.app 实样]]（`2026-12-06` | `macOS` | `f4cc6504711e`）
- [[samples/[sample] macOS_202408_PoseidonStealer_Setup_332KB_CppFatMachO_ZeroPlaintext_6427baa1|macOS 2024-08 PoseidonStealer（首次入库家族）setup 332 KB 全加密无明文 C++ 通用胖二进制窃密器实样]]（`6427baa1ce5b` · `macOS` · 本地实样已落盘）
- [[samples/[sample] macOS_AMOS_Odyssey_2025May_FileDMG_PairedBinary_15b17ef3|[sample] macOS_AMOS_Odyssey_2025May_FileDMG_PairedBinary_15b17ef3（2025-05-12 AMOS/Odyssey同日配对File.dmg实样：402KB外层DMG与Wave 30同日169KB Odyssey File内核形成镜像-载荷完整配对）]]（`sha256:15b17ef342a4` · 本地实样已落盘）
- [[samples/[sample] macOS_Odyssey_2025May_FileLinkerSignedFat_59c00aab|[sample] macOS_Odyssey_2025May_FileLinkerSignedFat_59c00aab（2025-05-12 Odyssey窃密器File实样：169KB极简C++双架构Mach-O与File-55554944临时签名）]]（`sha256:59c00aab2126` · 本地实样已落盘）
