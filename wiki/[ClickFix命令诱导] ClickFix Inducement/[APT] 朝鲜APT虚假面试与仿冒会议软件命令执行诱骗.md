# [APT] 朝鲜 APT 虚假面试与仿冒会议软件命令执行诱骗

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2024–2026 · 全球（重点针对 Web3 / 区块链 / 开发者，Windows / macOS）
* **涉事软件与样本**：Contagious Interview（Lazarus / UNC1069 / DeceptiveDevelopment）旗下 BeaverTail、InvisibleFerret、OtterCookie、GolangGhost、FrostyFerret、FlexibleFerret、StoatWaffle、TsunamiKit；伪造会议软件 `MiroTalk.dmg`/`.msi`、伪造招聘站 `blocknovas[.]com`/`angeloper[.]com`/`softglide[.]co`/`lenvny[.]com`；核心 SHA-256：`ef9f49f14149bed09ca9f590d33e07f3a749e1971a31cb19a035da8d84f97aa0`、`b7b9e7637a42b5db746f1876a2ecb19330403ecb4ec6f5575db4d94df8ec79e8`、`9d9a25482e7e40e8e27fdb5a1d87a1c12839226c85d00c6605036bd1f4235b21`

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 朝鲜 APT 团伙在 LinkedIn、Telegram 或招聘平台伪装成高薪 Web3/AI 公司招聘官或风投机构（甚至构建全套空壳公司官网如 `blocknovas[.]com`），以高薪远程技术面试或合作洽谈为由联系目标开发者。 | **【高薪招聘 / 业务合作诱惑】**<br>邀请候选人参加在线视频面试、下载开源代码库完成「笔试编程任务」（如 `Chessfi`、`node-nvm-ssh`），或进入仿冒 Zoom/MiroTalk 会议室。 |
| **2. 诱导进入/下载** | 发送定制化假面试网站或仿冒会议客户端（`MiroTalk.dmg`/`.msi`、伪造 Zoom SDK）链接；候选人点击进入视频面试页后，页面故意触发「摄像头/麦克风权限被阻塞」或「音频驱动缺失」假故障弹窗。 | **【故障报错恐吓 / 驱动修复诱导】**<br>「Access to your camera or microphone is currently blocked. The camera drive discoverer on Windows has a race condition in its cache usage...」 |
| **3. 端内强迫交互** | • **ClickFake Interview 剪贴板劫持**：面试页利用 `copy` 事件劫持剪贴板，展示分步「修复驱动」按钮，诱导受害者复制并打开 Windows 运行框（`Win+R`）或 macOS 终端粘贴执行恶意命令；<br>• **macOS 系统密码框诱骗**：仿冒安装包/脚本在终端或 `osascript` 弹出高仿系统权限密码框，强迫输入本机管理员开机密码以放行后续载荷。 | **【安全防护核验 / 密码框诱骗】**<br>「Please enter your password to proceed.」 |
| **4. 盗刷/收割** | 命令执行或代码库 `npm install` 运行后，立即释放 BeaverTail、InvisibleFerret、OtterCookie 或 GolangGhost，静默窃取浏览器扩展加密钱包（MetaMask 等）、macOS 钥匙串（Keychain）、SSH 密钥、环境变量与云凭据，并回传至 C2（如 `95.164.17[.]24:1224`）或 JSON 存储服务中转。 | — |

### 汇聚信源与样本
* [Objective-See: BeaverTail & InvisibleFerret macOS Fake Interview Analysis (2024-07-15)](https://objective-see.org/blog/blog_0x7A.html)
* [Unit 42: North Korean Threat Actors Lure Tech Job Seekers as Fake Recruiters (2024-10-09)](https://unit42.paloaltonetworks.com/north-korean-threat-actors-lure-tech-job-seekers-as-fake-recruiters/)
* [NTT Security: Contagious Interview — OtterCookie Technical Analysis (2025-01-16)](https://jp.security.ntt/insights_resources/tech_blog/en-contagious-interview-ottercookie/)
* [Sekoia.io: ClickFake Interview Campaign by Lazarus (2025-03-31)](https://blog.sekoia.io/clickfake-interview-campaign-by-lazarus/)
* [Silent Push: Contagious Interview Front Companies (2025-04-24)](https://www.silentpush.com/blog/contagious-interview-front-companies/)
* [ESET: DeceptiveDevelopment — From Primitive Crypto Theft to AI-Based Deception (2025-09-25)](https://www.welivesecurity.com/en/eset-research/deceptivedevelopment-from-primitive-crypto-theft-to-sophisticated-ai-based-deception/)
* [Cisco Talos: BeaverTail and OtterCookie Campaign (2025-10-16)](https://blog.talosintelligence.com/beavertail-and-ottercookie/)
* [NVISO: Contagious Interview Actors Utilize JSON Storage Services (2025-11-13)](https://blog.nviso.eu/2025/11/13/contagious-interview-actors-now-utilize-json-storage-services-for-malware-delivery/)
* [Validin: Inside DPRK Fake Job Platform (2025-11-20)](https://www.validin.com/blog/inside_dprk_fake_job_platform/)
* [Google Cloud / Mandiant: UNC1069 Targets Cryptocurrency via AI Social Engineering & Fake Zoom ClickFix (2026-02-09)](https://cloud.google.com/blog/topics/threat-intelligence/unc1069-targets-cryptocurrency-ai-social-engineering)
* [Microsoft Security: Contagious Interview Malware Delivered Through Fake Developer Job Interviews (2026-03-11)](https://www.microsoft.com/en-us/security/blog/2026/03/11/contagious-interview-malware-delivered-through-fake-developer-job-interviews/)
