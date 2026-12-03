# [事件] 东南亚 MMRat 假政务应用 Protobuf 双模控屏与中东 WhatsApp 畸形图像木马 LANDFALL

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2024–2026 · 东南亚（印尼/越南/泰国/新加坡）与中东（伊拉克/土耳其/摩洛哥）
* **涉事软件与样本**：`GoldFactory` 同源木马 `MMRat`（包名 `com.mm.user`、`org.vrxzm.jxitu.qayhd`；样本 `f1a83ba21270e4a3280fd86b5f9003c4a863096deb808d99ca25441b614b76a9`、`7adfed014e7040bf04ff0900c9280fdda31a4f7517ec5012e6dcb974b`、二阶段 `SkyHook` `0de69fad50b9e0800ba0120fe2b2f7ebb414e1ae335149a77dae3544b0a46139`）及商业间谍软件 `LANDFALL`（畸形 DNG `9297888746158e38d320b05b27b0032b2cc29231be8990d87bc46f1e06456f93`、加载器 `b.so` `ffeeb0356abb56c5084756a5ab0a39002832403bca5290bb6d794d14b642ffe2`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | `MMRat` 冒充印尼税务总局（DJP `Coretax`）、人口局或越南/泰国国家电力局，通过语音电话叠加 WhatsApp 施压「税款逾期/立即断电」；若发现受害者使用 iPhone，客服直接口头强迫其向家人借用 Android 手机办理。`LANDFALL` 则通过 WhatsApp 直接投递伪装 `.jpeg` 的畸形 DNG 图像（`WhatsApp Image 2025-02-10 at 4.54.17 PM.jpeg`）触发三星解码库零点击漏洞 `CVE-2025-21042`。 | **【假冒印尼税务局 WhatsApp 官方客服】**<br>「Silahkan Bapak/Ibu install aplikasi resmi M-Pajak untuk melakukan pendaftarannya di apk tersebut. Berikut aplikasi resmi kami : https://pajak.crxind.com」<br>「Gunakan aplikasi CORETAX di」 |
| **2. 诱导进入/下载** | 受害者访问高仿 Google Play 商店落地页侧载 `M-Pajak` / `PEA Smart Plus` APK，页面附带分步图文指引诱导放行未知来源安装。 | **【伪装流畅优化与安装向导】**<br>「Apple installation tips: 1. Tối ưu hóa chi tiết và mở ứng dụng mượt mà hơn.」<br>「PEA Smart Plus: กรุณากรอกชื่อ / กรุณากรอกหมายเลขโทรศัพท์ / เข้าสู่ระบบ」 |
| **3. 端内强迫交互** | `MMRat` 一旦诱导开启无障碍服务，立即按内置多语种词表（`始終允許`、`Start now`、`ALLOW ONLY WHILE IN USE`、`本次运行允许`）自动连点批准录屏、短信与悬浮窗权限，下发黑屏遮罩（`OPEN_BLACK_MASK`）冻结屏幕，并以 RTSP 视频流 + 每秒递归抓取无障碍 UI 节点树（绕过网银 `FLAG_SECURE` 防截屏）双模监控录入锁屏 PIN。 | **【多语种系统权限弹窗自动点击词表】**<br>硬编码匹配点击「始終允許」「Start now」「关闭」「本次运行允许」「ALLOW」跳过二次确认。 |
| **4. 盗刷/收割** | `MMRat` 趁夜间设备闲置发送自定义 Protobuf 指令 `WAKE_UP_DEVICE` 与 `UNLOCK_SCREEN` 唤醒解锁手机洗空网银后执行 `UNINSTALL_APP` 自毁；`LANDFALL` 则动态篡改内存 SELinux 策略驻留 `/data/data/com.samsung.ipservice/files/` 窃取通话录音、定位与 WhatsApp 全量消息。 | — |

### 汇聚信源与样本
* [Trend Micro: MMRat Carries Out Bank Fraud Via Fake App Stores (2023/2024)](https://www.trendmicro.com/en_us/research/23/h/mmrat-carries-out-bank-fraud-via-fake-app-stores.html)
* [Group-IB: Hook for Gold — Inside GoldFactory's Campaign That Turns Apps Into Goldmines (2025)](https://www.group-ib.com/blog/turning-apps-into-gold/)
* [Palo Alto Unit 42: LANDFALL — New Commercial-Grade Android Spyware Targeting Samsung Devices (2025)](https://unit42.paloaltonetworks.com/landfall-is-new-commercial-grade-android-spyware/)
* [Group-IB: Beyond Tax Returns — How Shared Malware Infrastructure Scales Brand Abuse In Indonesia (2026)](https://www.group-ib.com/blog/indonesia-tax-impersonation-goldfactory-malware/)
