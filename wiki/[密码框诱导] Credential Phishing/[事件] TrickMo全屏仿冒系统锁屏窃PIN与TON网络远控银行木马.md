# [事件] TrickMo 全屏仿冒系统锁屏窃 PIN 与 TON 网络远控银行木马

* **攻击类型**：密码框诱导
* **活跃时间与地区**：2023–2026 · 加拿大、阿联酋、土耳其、德国、法国、意大利、奥地利（C2 暴露 13,000+ 受害者 IP）
* **涉事软件与样本**：Dropper `TikTokApp18+`（`com.app16330.core20461` `01889a9ec2abecb73e5e8792be68a4e3bc7dcbe1c3f19ac06763682d63aa8c21`）、主体 `Google Play Services`（`uncle.collop416.wifekin78` `e2e218ddf698b4c0099fd2a9619d6912a71f75beb51669a4e3ae4fc71f745d03`）、动态载荷 `dex.module`（`4cd8635062ff6b0885216a0b1658ebcb2938b670f7ac08ecb0b5fb85d8973ea0`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过 Facebook 广告与钓鱼页投放伪装成 `TikTokApp18+`、`Live Streaming`、`OnStream` 或 `Google Chrome` 的侧载 Dropper，使用畸形 ZIP 目录头与 JSONPacker 抗静态分析。 | **【成人流媒体与系统组件伪装】**<br>（一手报告以截图呈现，未披露逐字诱骗原话） |
| **2. 诱导进入/下载** | 释放伪装为 `Google Play Services` 的主体 APK 后，持续弹窗胁迫开启 `AccessibilityService`，获权后自动点击授予其余高危权限并篡改默认短信应用静默拦截 OTP。 | — |
| **3. 端内强迫交互** | 通过全屏 WebView 加载外部 HTML **高仿 Android 原生系统锁屏页面**，诱骗受害者输入锁屏 PIN 或手势图案并经 JS 绑定 `getAndroidID` 回传；同时对银行、钱包与认证器 App 弹出覆盖层、录屏与 VNC 远控，隐藏桌面图标并在用户尝试卸载时弹出干扰窗阻断卸载。 | — |
| **4. 盗刷/收割** | 2026 新变种将 C2 迁至 TON 网络（`.adnl`）并内置 SSH 隧道与 SOCKS5 代理，在夜间远程解锁受害者手机完成设备端欺诈转账（DTO）。 | — |

### 汇聚信源与样本
* [ThreatFabric: New TrickMo Variant — Device Take Over Targeting Banking, Fintech, Wallet & Auth Apps](https://www.threatfabric.com/blogs/new-trickmo-variant-device-take-over-malware-targeting-banking-fintech-wallet-auth-app)
* [Cleafy Labs: A New TrickMo Saga — From Banking Trojan to Victim's Data Leak](https://www.cleafy.com/cleafy-labs/a-new-trickmo-saga-from-banking-trojan-to-victims-data-leak)
* [Zimperium: Expanding the Investigation — Deep Dive into Latest TrickMo Samples](https://zimperium.com/blog/expanding-the-investigation-deep-dive-into-latest-trickmo-samples)
