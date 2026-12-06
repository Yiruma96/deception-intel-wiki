# [事件] Godfather Tech（教父科技 / 飞鹰框架）182 家银行覆盖层与 AI 选靶

* **攻击类型**：密码框诱导（动态 HTML 覆盖层 + 锁屏 PIN + 活体录像 + OCR）
* **活跃时间与地区**：2026 · 全球 56 国/地区（含支付宝、微信支付及 182 家银行）
* **涉事软件与样本**：中文黑产 Telegram 售卖工具包 **Godfather Tech / Flying Eagle（雄鹰/飞鹰）/ PandaV7**，支持自定义图标与包名生成仿冒 Chrome / Google Play / 公检法与金融 App

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 仿冒装包与权限收割** | 伪装 Chrome、Google Play 或政务/金融应用诱导侧载，索取无障碍、短信、通知及设备管理员权限 | — |
| **2. 动态覆盖层窃密与活体录制** | 监测 182 家银行与 38 个加密/支付平台（含 Alipay、WeChatPay）启动，弹出高仿登录覆盖层窃取账密、支付 PIN 与 2FA 码；同时捕获锁屏 PIN/手势，并用 OCR 扫描相册银行卡与证件、录制活体人脸视频绕过银行刷脸 | — |
| **3. 大模型余额估测与黑屏远控** | 后台面板将拦截到的银行短信送入大模型估算受害者账户余额，按财富排序优先针对高净值目标弹黑屏/假更新遮罩实施远控盗刷，并支持隐藏图标、对抗卸载与自毁指令 | — |

### 汇聚信源与样本
* [CloudSEK: 182 Banks, 38 Crypto Platforms - Godfather Tech Arsenal (2026-11-27)](https://www.cloudsek.com/blog/182-banks-38-crypto-platforms-one-toolkit-the-godfather-tech-android-fraud-arsenal)
* [The Hacker News: Android Malware Targets 182 Banks With AI (2026-11-30)](https://thehackernews.com/2026/11/android-malware-targets-182-banks-and.html)
* [CVERC：《网络空间安全态势分析报告(2026)》飞鹰框架剖析 (2026-09-11)](https://www.cverc.org.cn/head/jishubaogao/wlkjaqtsfxbg2026.pdf)

### 实测在野样本逆向剖析（直接挂载）
- [GodFather (`com.rduzmauwns.jieliysagr` / `0b72c225`) — 版本号伪装+8秒死循环三星专用无障碍深链与VNC隐私承诺话术实测逆向](samples/[sample]%20GodFather_com.rduzmauwns.jieliysagr_0b72c225.md)
- [GodFather (`com.simplemobiletools.smsmessenger` / `6e0d01c4`) — Obfuscapk签发+藏身RSUPPORT命名空间10项劫持API实测逆向](samples/[sample]%20GodFather_com.simplemobiletools.smsmessenger_6e0d01c4.md)
