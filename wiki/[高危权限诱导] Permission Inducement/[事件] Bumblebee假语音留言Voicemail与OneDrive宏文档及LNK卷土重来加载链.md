# [事件] Bumblebee 假语音留言 Voicemail 与 OneDrive 宏文档及 LNK 卷土重来加载链

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2025（遭 Operation Endgame 打击后于 2024 年 10 月及 2025 年 6 月多次复出）· 美国及全球企业
* **涉事软件与样本**：`Bumblebee`（OneDrive 伪装文档 `ReleaseEvans#96.docm` `0cef17ba672793d8e32216240706cf46e3a2894d0e558906a1782405a8f4decf`、`Report-41952.lnk`、载荷 `w_ver.dll` `c34e5d36bd3a9a6fca92e900ab015aa50bb20d2cd6c0b6e03d070efe09ee689a`、C2 `q905hr35.life`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 群发附带 OneDrive 链接的假语音留言通知邮件，或投递含 `Report-41952.lnk` 快捷方式的压缩包。 | **【假语音留言邮件主题原文】**<br>邮件主题：「Voicemail February」 |
| **2. 诱导进入/下载** | 受害者打开 `.docm` 启用 VBA 宏，或双击压缩包内的 `.lnk` 快捷方式触发 PowerShell / `msiexec` 静默下载指令。 | — |
| **3. 端内强迫交互** | 经 `wscript` / PowerShell 拉取 `%AppData%\y.msi` 并在内存中加载 `w_ver.dll` 建立持久化通道。 | — |
| **4. 盗刷/收割** | 回连 C2 为后续 `Cobalt Strike` 信标与 `Akira` 勒索软件提供企业内网初始访问入口。 | — |

### 汇聚信源与样本
* [Proofpoint: Security Brief — Bumblebee Buzzes Back in Black (2024-02-13)](https://www.proofpoint.com/us/blog/threat-insight/bumblebee-buzzes-back-black)
* [Netskope Threat Labs: New Bumblebee Loader Infection Chain Signals Resurgence (2024-10-18)](https://www.netskope.com/de/blog/new-bumblebee-loader-infection-chain-signals-possible-resurgence)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_202111_FluBot_Voicemail_WiFiMasterPkgSpoof_ResetPwd_36158735|Android 2021-11 FluBot 语音留言诱饵 Voicemail（冒用国内 WiFi 万能钥匙包名 com.snda.wifilocating + 改密原语实样）]]（`36158735c544` · `Android` · 本地实样已落盘）
- [[samples/[sample] Windows_IcedID_OneNote_DoubleClickOverlay_WScriptVBS_4cdab057|Windows IcedID OneNote 陷阱 RussvetLLC_Invoice.one（首例 *double click to open 视觉遮罩隐藏 VBS 实样）]]（`4cdab0573e8b`，`Windows`，永久落盘验证）
