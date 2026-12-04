# [APT] 酒店与客机恶意 Wi-Fi 强制门户劫持（CaptiveCrunch 伪系统更新与设备码钓鱼）

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2025–2026 · 全球商旅酒店、会议中心及航空客舱
* **涉事软件与样本**：被劫持酒店 Captive Portal 网关、便携式 `WiFi Pineapple` Evil Twin 热点，以及 `Storm-2945` / `CaptiveCrunch` 投递的 `CornFlake` 远控（`918fa52ae45ed60ba7cc8bdc99c3cbe9ab92e0375ec31fc05d0d4513be11c593`）、`ChocoShell` 窃密器（`be99857449d2856dd5a84e21c8a3d5e0e01456adb44062ddec5a6b4970d8d42c`）与 `FruitStone` 控制端

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 攻击者入侵商旅酒店或会场路由器并篡改 DHCP DNS 与 WPAD 代理配置，或在机场候机厅、客机客舱架设同名免费 Wi-Fi 恶意双胞胎热点，自动拦截系统联网探测请求（`msftconnecttest.com`、`captive.apple.com`、`connectivitycheck.gstatic.com`）强弹认证门户。 | **【伪装酒店/客机免费 Wi-Fi 联网认证】**<br>利用系统级 Captive Portal 自动弹窗劫持旅客终端首次联网入口。 |
| **2. 诱导进入/下载** | 门户按目标操作系统分流诱导：支线 A 将办公终端重定向至仿冒 `ms365-live[.]com` 页面诱导完成 Entra ID 设备码授权或社交账号登录；支线 B 弹出伪造「网络驱动异常需修复」提示或强制侧载 Android 网络认证组件。 | **【伪装驱动修复与联网登录】**<br>以「完成安全身份认证方可接入无线网络」或「缺少必要网络驱动更新」阻断正常上网。 |
| **3. 端内强迫交互** | 受害人按门户指引执行修复动作或安装包后，木马 `CornFlake` 在前台连续渲染多达 8 种高度逼真的原生系统进度窗口（涵盖 Windows Update、Windows Security 扫描、DirectX 与 VC++ 运行库安装界面），利用长耗时假进度条麻痹用户、阻断怀疑与中途关机。 | **【仿真原生系统更新与安全扫描进度窗】**<br>伪造系统更新与安全扫描前台阻塞界面掩护后台静默驻留。 |
| **4. 盗刷/收割** | 后台 `ChocoShell` 绕过浏览器应用绑定加密（ABE）静默窃取会话 Cookie、Microsoft 365 `.tbres` 令牌与明文 Wi-Fi 密码；客舱 Evil Twin 案例则直接截获旅客输入的社交与云盘账号密码盗取私密文件。 | — |







### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `123.exe` | `918fa52ae45ed60b...` | 静态解包与代码/载荷逆向实证 | [查看完整逆向](./samples/%5Bsample%5D%20UnknownFamily_123.exe_918fa52a.md) |
| `123.ps1` | `be99857449d2856d...` | 静态解包与代码/载荷逆向实证 | [查看完整逆向](./samples/%5Bsample%5D%20UnknownFamily_123.ps1_be998574.md) |

### 汇聚信源与样本
* [Microsoft Security Blog: CaptiveCrunch — Midnight Blizzard targets travelers worldwide for malware delivery and credential theft (2026-07-31)](https://www.microsoft.com/en-us/security/blog/2026/07/31/captivecrunch-midnight-blizzard-targets-travelers-worldwide-for-malware-delivery-and-credential-theft/)
* [ReliaQuest: DNS Poisoning Tactics Expand to Hospitality (2026-07-23)](https://reliaquest.com/blog/threat-spotlight-dns-poisoning-tactics-expand-to-hospitality/)
* [Australian Federal Police: WA man jailed for stealing intimate material and using 'evil twin' WiFi (2025-11-28)](https://www.afp.gov.au/news-centre/media-release/wa-man-jailed-stealing-intimate-material-and-using-evil-twin-wifi)
