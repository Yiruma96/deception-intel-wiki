# [事件] Google 与 Bing 搜索广告仿冒安装包斗篷投毒（7-Zip / PuTTY / WinSCP / OBS / Homebrew）

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2024–2026 · 全球桌面端（Windows 与 macOS 开发者及办公人群）
* **涉事软件与样本**：伪装官方下载站的带毒安装包与终端脚本，包括 `7-Zip`（`Uphero.exe` `e7291095de78484039fdc82106d191bf41b7469811c4e31b4228227911d25027`、`hero.exe` `b7a7013b951c3cea178ece3363e3dd06626b9b98ee27ebfd7c161d0bbcfbd894`）、`PuTTY` / `WinSCP`（`Nitrogen` `python311.dll` `500574522dbcde5e6c89803c3dca7f857f73e0868fd7f8d2f437f3cc31ce9e8d`、`Oyster` `MSTeamsSetup_c_l_.exe` `574c70e84ecdad901385a1ebf38f2ee74c446034e97c33a92b52f3a2fddcd822` / `CleanUp30.dll` `cfc2fe7236da1609b0db1b2981ca318bfd5fbbb65c945b5f26df26d9f948cbb4`）、`OBS Studio`（`FakeBat` `07b0c5e7d77629d050d256fa270d21a152b6ef8409f08ecc47899253aff78029`）、`Arc Browser`（`Poseidon` `c1693ee747e31541919f84dfa89e36ca5b74074044b181656d95d7f40af34a05`）及 macOS `Homebrew` / `Teams`（`AMOS` `7120703c25575607c396391964814c0bd10811db47957750e11b97b9f3c36b5d`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 竞价购买 Google / Bing 搜索赞助广告置顶位，利用广告展示 URL 与实际落地页分离机制直接展示真官网域名（如展示 `brew.sh` 但点击后静默跳往 `brewe.sh`、`puttty.org`、`wnscp.net`、`7zip.com`），并在服务端实施 IP、地域、Referer 与设备指纹斗篷分流（安全爬虫或非目标流量一律跳回正版官网）。 | **【搜索赞助广告官方域名视觉欺骗】**<br>「brew.sh」（广告展示官方域名，实际跳转 `brewe.sh`）<br>「macOS Application Download — Terminal & DMG Options」 |
| **2. 诱导进入/下载** | Windows 落地页下发与官网同名的 `.msix` / `.zip` / `.msi` 安装包；macOS 落地页则并排提供「DMG 安装或终端一键安装」双选项，将终端粘贴执行包装为面向熟练开发者的快捷通道。 | **【开发者快捷终端通道诱导】**<br>「Download for macOS — DMG or via bash」<br>「Get the latest macOS application using DMG installer or terminal command installation method」<br>「For experienced users」 |
| **3. 端内强迫交互** | Windows 木马包率先释放并正常拉起真实正版安装界面（如真 `7zfm.exe`、`WinSCP` 或 `PuTTY`，外层标 `0.80` 而内嵌包实为 `0.78`）消除戒心；macOS 恶意 `.dmg` 则用自定义挂载背景图诱导绕过 Gatekeeper 公证拦截，并弹窗索取系统开机密码。 | **【绕过公证指引与伪造系统密码框】**<br>「Right-Click + Open」 / 「Drag to Terminal」<br>「Enter your device password」 / 「confirm the installation」 |
| **4. 盗刷/收割** | 后台利用白加黑侧加载或终端权限静默植入 `Oyster`、`Nitrogen`、`AMOS`/`Poseidon` 窃取浏览器会话、SSH 私钥、钥匙串与插件钱包，或将家用电脑变为 `UpStage` 犯罪代理节点。 | — |

### 汇聚信源与样本
* [ThreatDown / Malwarebytes: FakeBat delivered via several active malvertising campaigns (2024-03)](https://www.threatdown.com/blog/fakebat-delivered-via-several-active-malvertising-campaigns/)
* [Rapid7: Ongoing Malvertising Campaign leads to Ransomware (2024-05-13)](https://www.rapid7.com/blog/post/2024/05/13/ongoing-malvertising-campaign-leads-to-ransomware/)
* [Malwarebytes: 'Poseidon' Mac stealer distributed via Google ads (2024-06)](https://www.malwarebytes.com/blog/news/2024/06/poseidon-mac-stealer-distributed-via-google-ads)
* [Rapid7: Malvertising Campaign Leads to Execution of Oyster Backdoor (2024-06-17)](https://www.rapid7.com/blog/post/2024/06/17/malvertising-campaign-leads-to-execution-of-oyster-backdoor/)
* [Malwarebytes: Fake Microsoft Teams for Mac delivers Atomic Stealer (2024-07)](https://www.malwarebytes.com/blog/threat-intel/2024/07/fake-microsoft-teams-for-mac-delivers-atomic-stealer)
* [SecurityWeek: Homebrew macOS Users Targeted With Information Stealer Malware (2025-01)](https://www.securityweek.com/homebrew-macos-users-targeted-with-information-stealer-malware/)
* [Red Canary: Intelligence Insights — Oyster / Broomstick SEO Poisoning (2025-07)](https://redcanary.com/blog/threat-intelligence/intelligence-insights-july-2025/)
* [Huntress: The Fake Download That Steals Everything — Deceptive Installers Targeting macOS Users (2025)](https://www.huntress.com/blog/deceptive-installers-macos-infostealers)
* [Malwarebytes: Fake 7-Zip downloads are turning home PCs into proxy nodes (2026-02)](https://www.malwarebytes.com/blog/threat-intel/2026/02/fake-7-zip-downloads-are-turning-home-pcs-into-proxy-nodes)
