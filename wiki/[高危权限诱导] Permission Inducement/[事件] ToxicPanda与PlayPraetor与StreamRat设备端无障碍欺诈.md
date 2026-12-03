# [事件] ToxicPanda 2.0 / PlayPraetor / StreamRat 设备端无障碍欺诈

* **攻击类型**：高危权限诱导（Android 无障碍服务 + 录屏 + 设备管理器）
* **活跃时间与地区**：2024–2026 · 欧亚及拉美（覆盖近 350 家金融机构）
* **涉事软件与样本**：**ToxicPanda 2.0**（C2 `cctvv2[.]com/panel` 等，AWS S3 桶分发）；**StreamRat**（Meta/TikTok 广告仿冒免费 TV 流媒体“Steamtv Esp”，触达约 57 万潜在受害者）；**Albiriox**（`com.nmz.nmz`，监控 400+ 金融与加密 App）；**ClayRat v3.0.8**（700+ 独立 APK）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 广告/假商店引流与空洞 VPN 断网** | 借 Meta/TikTok 广告或仿冒下载页诱导两阶段安装；ToxicPanda 2.0 先骗取本地 VPN 权限阻断 Google Play / Play Services 联网校验 | **【免费福利 / 伪装系统服务】**<br>ToxicPanda 2.0 诱导设备管理器弹窗原话：「System service requires administrator privileges.」 |
| **2. 无障碍自动化提权与自启动白名单** | 诱导开启无障碍权限后，覆盖全屏假「System Update」页面掩护，自动跳转小米 MIUI 安全中心、三星智能管理器等页面点击「允许/不优化」，ToxicPanda 2.0 进一步自配对无线调试 ADB | — |
| **3. 覆盖层窃密与设备锁死** | 监控前台金融 App 弹出透明覆盖层或全屏 WebView 登录框窃取凭据与 PIN；ToxicPanda 2.0 借设备管理器 `<admPwd>` 调用 `DevicePolicyManager.resetPassword()` 重置锁屏密码，或经 VNC / 黑屏静音实施设备端转账 | — |

### 汇聚信源与样本
* [CyCraft: ToxicPanda 2.0 Goes Global (2026-10-14)](https://www.cycraft.com/en/post/toxicpanda-en-20261014)
* [Cleafy: ToxicPanda Android Banking Trojan (2024-11-04)](https://www.cleafy.com/cleafy-labs/toxicpanda-a-new-android-banking-trojan-from-asia-hit-europe-and-latam)
* [ThreatFabric: Uncovering StreamRat (2026-09-02)](https://www.threatfabric.com/blogs/from-meta-ads-to-full-device-takeover-uncovering-streamrat)
* [Cleafy: Albiriox Exposed (2025-11-27)](https://www.cleafy.com/cleafy-labs/albiriox-rat-mobile-malware-targeting-global-finance-and-crypto-wallets)
* [Zimperium: Return of ClayRat (2025-12-04)](https://zimperium.com/blog/return-of-clayrat-expanded-features-and-techniques)
