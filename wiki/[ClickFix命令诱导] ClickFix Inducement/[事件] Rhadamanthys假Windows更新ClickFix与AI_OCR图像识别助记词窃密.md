# [事件] Rhadamanthys 假 Windows 更新全屏 ClickFix 与 AI OCR 图像识别助记词窃密

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2024–2026 · 欧洲、北美与拉美（v0.7.0 集成 AI OCR 助记词扫描，2025 年 11 月遭 Operation Endgame 打击后仍被多团伙复用）
* **涉事软件与样本**：`Rhadamanthys`（版权侵权邮件诱饵 `Evidence of infringement.pdf` + 侧载 `VolkUpdater0987.dll`、全屏假 Windows 更新 ClickFix 页与资源图片隐写 Shellcode）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过威胁 48 小时追责的版权侵权法务邮件、恶意广告或被黑网站弹出全屏高仿 Windows 更新界面。 | **【全屏假 Windows 安全更新 95% 卡住催促安装原文】**<br>「Working on updates. Please do not turn off your computer. Part 3 of 3: Check security 95% complete. Attention! To complete the update, install the critical Security Update」 |
| **2. 诱导进入/下载** | 诱导用户按 ClickFix 步骤打开「运行」框粘贴执行 `mshta.exe` / PowerShell 指令，或借合法 PDF 阅读器侧载恶意 DLL。 | — |
| **3. 端内强迫交互** | 从正常资源图片像素中提取隐写 Shellcode 并在内存中无文件加载 `Rhadamanthys` 主体，绕过传统杀软。 | — |
| **4. 盗刷/收割** | 除全量浏览器凭据外，调用内置 **AI OCR 图像识别引擎**自动扫描受害者硬盘中的截图与照片，精准提取加密货币助记词（Seed Phrases）回传盗币。 | — |

### 汇聚信源与样本
* [Recorded Future: Rhadamanthys Stealer Adds Innovative AI OCR Feature in Version 0.7.0](https://www.recordedfuture.com/research/rhadamanthys-stealer-adds-innovative-ai-feature-version)
* [Malwarebytes: New ClickFix Wave Infects Users with Hidden Malware in Images & Fake Windows Updates (2025-11)](https://www.malwarebytes.com/blog/news/2025/11/new-clickfix-wave-infects-users-with-hidden-malware-in-images-and-fake-windows-updates)
* [Proofpoint: Operation Endgame Quakes Rhadamanthys](https://www.proofpoint.com/us/blog/threat-insight/operation-endgame-quakes-rhadamanthys)
