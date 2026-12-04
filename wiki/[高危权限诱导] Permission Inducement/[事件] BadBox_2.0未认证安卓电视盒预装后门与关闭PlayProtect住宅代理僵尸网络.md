# [事件] BadBox 2.0 未认证安卓电视盒预装后门与关闭 Play Protect 住宅代理僵尸网络

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2025–2026 · 全球数百万台廉价未认证 AOSP 安卓电视盒、平板与车载终端（美、欧、亚家庭宽带）
* **涉事软件与样本**：`BadBox 2.0`（预装/侧载 `LongTV` 系列流媒体应用、24 款与 Google Play 同名 Evil Twin 应用、`BB2DOOR` 后门及 `Low5` HTML5 广告变现域名）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 以“解锁免费看全球流媒体”的低价非认证安卓电视盒或第三方应用市场工具吸引家庭用户购买或侧载。 | **【免费流媒体与解锁设备卖点】**<br>（FBI 与 HUMAN 报告未公布逐字界面文案） |
| **2. 诱导进入/下载** | 设备首次开机配置或安装第三方流媒体包时，诱导用户手动**关闭 Google Play Protect** 并放行「允许安装未知来源应用」。 | — |
| **3. 端内强迫交互** | 固件预置或侧载的 `BB2DOOR` 后门静默连回 C2，动态拉取并执行欺诈模块与恶意 APK。 | — |
| **4. 盗刷/收割** | 后台启动隐藏 WebView 刷取海量虚假广告点击，并将受害家庭宽带直接接入黑产住宅代理（Residential Proxy）网络对外转售用于掩护下游网络犯罪。 | — |

### 汇聚信源与样本
* [HUMAN Security: Satori Threat Intelligence Disruption — BADBOX 2.0 Targets Consumer Devices (2025-03-05)](https://www.humansecurity.com/learn/blog/satori-threat-intelligence-disruption-badbox-2-0/)
* [FBI Public Service Announcement I-060525: Home Internet Connected Devices Facilitate Criminal Activity (2025-06-05)](https://www.fbi.gov/investigate/cyber/alerts/2025/home-internet-connected-devices-facilitate-criminal-activity)
