# [事件] Spectrum Security 拆解 ArcticRAT 技术链路（2026-11）：`VlockPJO` 黑洞 VPN 致盲 Play Protect、锁屏覆盖与无线 ADB 清锁链

- **追踪批次**：`Hop-174A`
- **涉及地区**：全球（仿冒 Amazon/TikTok/文件管理器/加密应用的假 Google Play 页）
- **披露/更新时间**：2026-11-19
- **§0 准入自检**：满足 §0 准入要求：基于 Spectrum Security 对 ArcticRAT 的细粒度技术与日志拆解，补齐空路由本地 VPN `VlockPJO` 致盲 Play Protect、锁屏 PIN 钓鱼覆盖、假勒索锁屏、无线 ADB 清除锁屏及 xAI Grok API 缓存路径。

## 1. 机制与诱骗面综述

2026 年 11 月 19 日，Spectrum Security 发布 **ArcticRAT** 威胁检测与 IOC 深度拆解：该木马无需利用任何 CVE 漏洞，完全依托社会工程与高危权限组合实现整机沦陷。其投放器通过托管在 AWS 存储桶上的假 Google Play 页面（仿冒 Amazon、TikTok、文件管理器与加密应用）分发，安装后率先拉起名为 **`VlockPJO`** 的空路由本地 VPN（Null-Routing VPN）以致盲 Google Play Protect 云端校验，随后从内置资产释放主载荷，开放多端口实时服务（TCP 9999 C2、8888 HVNC、5055 投屏、5058 无障碍控制、5000 麦克风监听），支持锁屏 PIN 钓鱼覆盖、假勒索锁屏、无线 ADB 清除锁屏，并调用 **xAI Grok API** 分类银行/加密 App 及提取短信 OTP 与转账通知（缓存于 `/storage/emulated/0/config/AI_DATA/`）。

## 2. 端侧四阶段交互链

1. 阶段 1（AWS 假商店页侧载投递）：经由恶意广告、钓鱼短信与论坛链接引流至高仿 Google Play 页面，从 AWS 存储桶诱导下载仿冒 Amazon/TikTok/文件管理器的投放器。
2. 阶段 2（`VlockPJO` 黑洞 VPN 致盲防护并释包）：投放器引导启动名为 `VlockPJO` 的本地空路由 VPN 截断 Google Play Protect 云端安全校验，趁机静默安装内置主载荷。
3. 阶段 3（全端口权限接管与锁屏窃密）：诱骗授予无障碍与无线调试权限后，同步开启 HVNC、投屏、麦克风与无障碍控制通道，借助锁屏钓鱼覆盖页骗取 PIN，甚至利用无线 ADB 清除锁屏或弹出假勒索锁屏。
4. 阶段 4（Grok API 短信分拣与缓存落盘）：响应 C2 指令调用 xAI Grok API 自动从窃取短信中提取余额、转账通知与 OTP，结果暂存于 `/storage/emulated/0/config/AI_DATA/` 并回传。

## 3. 核心要点提炼

- 本地空路由 VPN 致盲 Play Protect：`VlockPJO` 精准演示了恶意应用借 `VpnService` 屏蔽系统安全云端查杀的实战手法。
- 无 CVE 零漏洞全机接管：仅靠侧载 + 本地 VPN + 无障碍 + 无线调试即可实现锁屏窃取、清锁与音视频实时监听。
- 清晰取证与网络指标：`/storage/emulated/0/config/AI_DATA/` 缓存目录及 9999/8888/5055/5058/5000 原生 TCP 端口分布为端网检测提供明确锚点。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：建立“未知应用启动空路由本地 VPN（阻断 Play Protect 域名）+ 释放本地资产 APK + 开启多端口原生 TCP 投屏/HVNC”的复合拦截图谱。
- **HSDR（高敏权限动态收敛）**：禁止非官方安全/网络应用的 `VpnService` 拦截系统安全服务流量，并对无线 ADB 与锁屏覆盖权限实施强隔离。
- **page-tagger**：识别高仿 Google Play 下载页、伪造锁屏 PIN 输入覆盖页与假勒索锁屏界面。
- **3B Agent**：串联假商店下载来源、本地黑洞 VPN 激活与异常短信批量外传至外部 LLM API 行为，第一时间熔断并清理。

## 5. 一手验证来源

- [ArcticRAT AI-powered Android RAT threat: detection, logs and IOCs - Spectrum Security](https://www.spectrum.security/threats/arcticrat-ai-powered-android-rat)
