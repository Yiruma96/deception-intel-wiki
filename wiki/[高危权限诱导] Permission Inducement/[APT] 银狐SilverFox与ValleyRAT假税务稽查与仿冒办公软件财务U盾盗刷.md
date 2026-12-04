# [APT] 银狐（Silver Fox / 游蛇 / ValleyRAT / Winos 4.0）假税务稽查与仿冒办公软件劫持财务 U 盾盗刷

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 中国大陆及华语政企财税、会计与电商客服终端（Windows 桌面端为主）
* **涉事软件与样本**：银狐（`SwimSnake` / `UTG-Q-1000` / 分支 `甲蚁 G01`、`镜昙 G02`、`金钩 G03`）投递的 `ValleyRAT` / `Winos 4.0` 家族；核心样本含 `AMD.0903002123.img`（`1886e9fb95c4b1a62ae192e688f583f9d4c444f02082a7768041603517f52f52`）、`instell_s2.0.03.exe`（`285b3bc94b18ac314c6a4e9d2fc39383a46a459b5e5db8d627dd8b8db6b79743`）、仿冒 DeepSeek `Dssiookle_setup.zip`（`7ed2a077a1ce34fcb182e5135ae75ad7bd96207c3204c9f343095f967bfa109f`）、`传票.rar`（`afb5f0fac5f19b30d698a1d9cfb234b15c7e8d38c3adfe0e92abc65804b3afb1`）、`出纳人员必备软件1051.exe`（`f839618112b2c2beaa617567cf8487e3c6155541b12a8fb31dc364bc25962496`）、双驱动加载器 `d24fffc34e45c168ea4498f51a7d9f7f074d469c8d4317e8e2205c33a99b5364` 及插件 `Background Screen.dll`（`a57dd44b7bc6233496657867cf053199213289f58c1c3c8d4eb565ed3707deb1`）、`Remote Chat.dll`（`35fbedfafa9a2267d8eab711ce0e9db66dca304a4b4379d7a965ce3893b51fc1`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 双轨精准围猎企业财务与出纳：① 在微信、QQ、钉钉工作群或私聊冒充税务稽查科长、客户法务投递带解压密码的稽查名单、电子发票或违纪裁员压缩包（常选周五下班前施压）；② 在国内搜索引擎竞价投放仿冒 `WPS Office`、`ToDesk`、`向日葵`、`钉钉`、`抖店` 与 `DeepSeek 桌面版` 下载站。 | **【税务稽查恐吓与违约催办话术】**<br>诱饵文件名：「金稅四期（电脑版）-uninstall.msi」「违规-记录（1）.rar」「2026 年最新税务合规稽查通知.zip」「出纳人员必备软件1051.exe」<br>聊天与邮件原话：「拖欠合同款违约，请下载发票并转发财务确认」<br>「文件加密了，请关闭杀毒软件后解压」 |
| **2. 诱导进入/下载** | 钓鱼链接校验终端 UA，手机点开时强制提示改用电脑终端打开；仿冒下载站仅将「电脑版下载 / 立即下载」按钮直链恶意包（其余导航全跳真官网迷惑视线），安装后率先释放正版 WPS、ToDesk 或 Foxit 阅读器界面掩护。 | **【跨端强制分流与反沙箱假报错】**<br>提示「请使用电脑版」；PDF 内嵌按钮「登录官方办理」「《2025年个人财政补贴》声明」「立即申报」；环境不符时弹假报错：「The program does not support your configuration.」 |
| **3. 端内强迫交互** | 检测到本地安全软件时弹窗诱导财务手动退出防护，随后将系统 `PromptOnSecureDesktop` 置 0 关闭 UAC 安全桌面提示，加载合法签名漏洞驱动（BYOVD 如 `amsdk.sys`、`wsftprm.sys`）强杀 192 种安全进程，并将无文件核心插件写入注册表 `HKCU\Console` 持久驻留。 | — |
| **4. 盗刷/收割** | 借微信/QQ 解密模块、周期截屏与 USB 外设监控长期蹲守财务作息并实时感知**企业网银 U 盾未拔状态**；趁午休或夜间启用 `Background Screen.dll`（隐藏桌面后台浏览器自动化）静默制单复核并拉微信群扩散后秒退群，或调用 `Remote Chat.dll` 触发黑屏/锁屏蒙版阻断出纳干预，分笔盗刷对公账户巨额资金。 | — |

### 汇聚信源与样本
* [CVERC 国家计算机病毒应急处理中心：警惕「银狐」木马利用金税四期/五期名义传播 (2024-11-22)](https://www.cverc.org.cn/head/zhaiyao/news20241122-yinhu.htm)
* [CVERC：关于防范「银狐」木马年末针对财务人员攻击的预警报告 (2024-12-20)](https://www.cverc.org.cn/head/zhaiyao/news20241220-yinhu-2.htm)
* [安全内参·奇安信：仿冒 DeepSeek 官方客户端投递银狐木马分析 (2025-02)](https://www.secrss.com/articles/76358)
* [央视新闻·CVERC：警惕针对财税人员的所得税汇算木马病毒 (2025-04-25)](https://news.cctv.com/2025/04/25/ARTImRQthoBuCLhaQxRyYKZL250425.shtml)
* [Check Point Research: Silver Fox APT — Vulnerable Drivers & BYOVD (2025-08)](https://research.checkpoint.com/2025/silver-fox-apt-vulnerable-drivers/)
* [Check Point Research: Cracking ValleyRAT — From Builder Secrets to Kernel Rootkits (2025-12)](https://research.checkpoint.com/2025/cracking-valleyrat-from-builder-secrets-to-kernel-rootkits/)
* [Fortinet: Massive Winos 4.0 Campaigns Target Tax & E-Invoice Users (2026-02)](https://www.fortinet.com/blog/threat-research/massive-winos-40-campaigns-target-taiwan)
* [CVERC：关于防范银狐木马利用临时工作群双后缀名单钓鱼的预警 (2026-05-21)](https://www.cverc.org.cn/head/zhaiyao/news20260521-yhyj.htm)
* [安全内参·CNCERT：银狐「镜昙（G02）」专攻金融财税分支深度剖析 (2026-10)](https://www.secrss.com/articles/95000)
