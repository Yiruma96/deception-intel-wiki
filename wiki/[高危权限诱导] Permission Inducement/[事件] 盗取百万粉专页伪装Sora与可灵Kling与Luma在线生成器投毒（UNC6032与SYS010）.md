# [事件] 盗取百万粉专页伪装 Sora / 可灵 Kling / Luma 在线生成器投毒（UNC6032 / Noodlophile / SYS010）

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 全球社交平台与创作者桌面端（单波欧盟广告触达超 230 万用户）
* **涉事软件与样本**：`UNC6032`（`STARKVEIL` `d3f50dc61d8c2be665a2d3933e2668448edc31546fea84517f8e61237c6d2e5d`）、`Noodlophile Stealer`（`VideoDreamAI.zip` `67779bf7a2fa8838793b31a886125e157f4659cda9f2a491d9a7acb4defbfdf5`）、假可灵 `.NET AOT` 加载器（`f5b31bd394e0a3adb6bd175207b8c3ccc51850c8f2cee1149a8421736168e13e` + `PureHVNC` `b33e162a78b7b8e7dbbab5d1572d63814077fa524067ce79c37f52441b8bd384`）及 `SYS010`（强制扩展 `docs-helper.crx` `92686bac718b5853bc26abeafe3bd0d5a542060c94a8715e76dc1a62834f6691`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 先用版权侵权钓鱼私信夺取拥有数十万至 120 万粉丝的 Facebook 专页或 YouTube 认证频道，连夜改名为 `Mid-Journey AI`、`Sora AI`、`KLING-AI` 或 `Luma Dream AI Machine` 盗刷广告费精准投流。 | **【百万粉蓝V内测与限免广告标语】**<br>「Midjourney AI Free for 30 days」<br>「Convert Image to Video with AI」 / 「Start Free Now」 |
| **2. 诱导进入/下载** | 伪造在线 AI 视频生成工作台（`lumalabsai.in`、`klingaimedia.com`），诱导用户真实上传图片或输入提示词点击 `Generate`，播放数秒假渲染进度条后弹出 `Download` 下发“生成结果压缩包”；YouTube 幽灵网络则在下载页安抚用户暂时关闭杀软。 | **【伪生成下载按钮与关闭杀软安抚话术】**<br>交互流：「Start Free Now」→「Generate」→「Download」<br>免杀安抚：「Turn off Windows Defender temporarily」「Don't worry — the archive is clean. Defender may trigger a false alert due to the way Setup.exe works with installations.」 |
| **3. 端内强迫交互** | 解压文件利用 13–30 个盲文空白符（`U+2800`）或 292 字节韩文填充符将真实 `.exe` 推离视野，伪装成视频或图片（`Lumalabs_...mp4⠀⠀⠀⠀⠀⠀.exe`）；`SYS010` 变种则以每 3 秒一次（最多连续 99 次）死循环弹出 UAC 提权框逼迫用户点「是」，随后写入企业云托管策略锁死恶意扩展 `Docs Helper` 禁止卸载。 | **【伪装文档助手扩展简介】**<br>「A convenient extension to enhance your document experience.」 |
| **4. 盗刷/收割** | 窃取浏览器全量凭据与 48 种钱包插件；`Docs Helper` 趁浏览器失焦时后台静默读取并**永久删除 Gmail/Outlook 最新异地登录告警邮件**，同时接管受害者的企业广告账户投入下一轮病毒式投流。 | — |

### 汇聚信源与样本
* [Bitdefender Labs: AI meets next-gen info stealers in social media malvertising campaigns (2024-04)](https://www.bitdefender.com/en-us/blog/labs/ai-meets-next-gen-info-stealers-in-social-media-malvertising-campaigns)
* [Morphisec: New Noodlophile Stealer Distributes Via Fake AI Video Generation Platforms (2025-05)](https://www.morphisec.com/blog/new-noodlophile-stealer-fake-ai-video-generation-platforms/)
* [Google Cloud Mandiant: UNC6032 Cybercriminals Weaponize Fake AI Websites (2025-05)](https://cloud.google.com/blog/topics/threat-intelligence/cybercriminals-weaponize-fake-ai-websites)
* [Check Point Research: Impersonated Kling AI Site Installs Malware (2025-05)](https://research.checkpoint.com/2025/impersonated-kling-ai-site-installs-malware/)
* [Check Point Research: YouTube Ghost Network Malware Distribution Analysis (2025-10)](https://research.checkpoint.com/2025/youtube-ghost-network/)
* [Bitdefender Labs: SYS010 Reloaded — Malvertising Campaign Targeting Meta Business Accounts (2026-11)](https://www.bitdefender.com/en-us/blog/labs/sys010-reloaded-malvertising-campaign-targeting-meta-business-accounts)
