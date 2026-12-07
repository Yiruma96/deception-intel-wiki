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
- [[samples/[sample] Windows_202303_Emotet_vbn540_LeftRightSlice_WScriptVBS_TempTxtDrop_31fb4bf4|Windows 2023-03 Emotet（首次入库全球头号僵尸网络家族）切片混淆脚本 vbn540.vbs（89 KB Left/Right 拼接 wscript.exe //E:vbscript + GetSpecialFolder(51-7*7) 释放实样）]]（`2023-03-23` | `Windows` | `31fb4bf411dc`）
- [[samples/[sample] Windows_202505_Bumblebee_WirelessNetworkWatcher_GlobalSignEVSigned_DwmMsimg32Sideload_MSI_bd4a1d11|Windows 2025-05 Bumblebee（首次入库高端勒索加载器）木马化 NirSoft Wireless_Network_Watcher.msi（有效 GlobalSign EV 扩展验证代码签名 + dwm.exe 侧载 msimg32.dll 实样）]]（`2025-05-29` | `Windows` | `bd4a1d110e65`）
- [[samples/[sample] Windows_202304_QakBot_QuiONE_AzureCloudService_EmbeddedAprilClaimWSF_bbdde10c|Windows 2023-04 QakBot 伪装 Azure 云服务通知 OneNote 文档 Qui.one（1.11 MB 内嵌隐藏附件 AprilClaim(B5691).wsf 诱点击实样）]]（`2023-04-05` | `Windows` | `bbdde10ca285`）
- [[samples/[sample] Android_202111_FluBot_Voicemail_WiFiMasterPkgSpoof_ResetPwd_36158735|Android 2021-11 FluBot 语音留言诱饵 Voicemail（冒用国内 WiFi 万能钥匙包名 com.snda.wifilocating + 改密原语实样）]]（`36158735c544` · `Android` · 本地实样已落盘）
- [[samples/[sample] Windows_IcedID_OneNote_DoubleClickOverlay_WScriptVBS_4cdab057|Windows IcedID OneNote 陷阱 RussvetLLC_Invoice.one（首例 *double click to open 视觉遮罩隐藏 VBS 实样）]]（`4cdab0573e8b`，`Windows`，永久落盘验证）
