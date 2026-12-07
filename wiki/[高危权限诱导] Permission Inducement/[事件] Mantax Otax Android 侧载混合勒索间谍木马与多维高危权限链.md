# Mantax Otax Android 侧载混合勒索间谍木马与多维高危权限链

- **追踪批次**：`Hop 211A`（v8.2.5）
- **涉及地区**：尼日利亚及全球（Android 侧载用户）
- **披露/更新时间**：2026-10-06
- **所属子类**：`A1/A3/A5/A6（无障碍 + 设备管理器 + 假锁屏叠加 + MediaProjection 录屏）`（Android）
- **§0 准入自检**：通过（具备明确 App/界面诱骗或端侧授权边界突破环节、完整四阶段交互链及端侧四层检测落地）

## 1. 机制与诱骗面综述

尼日利亚国家计算机应急响应小组（ngCERT）于 2026 年 10 月 6 日发布预警，披露新型混合型 Android 勒索兼间谍木马 Mantax Otax。该家族完全通过第三方文件分享平台分发侧载 APK，安装后逐步诱导用户授予设备管理器、短信、通讯录、存储、相机及无障碍服务权限；不仅在旧版系统递归 AES 加密文件，还滥用 `MediaProjection` API 截屏录屏、静默前后置拍照、拦截短信 OTP，并利用仿冒系统锁屏叠加层窃取锁屏 PIN、在第二版加入触控阻断叠加层与 Firebase 实时勒索谈判界面。

## 2. 端侧四阶段交互链

1. 【阶段1·第三方文件平台侧载投递】攻击者通过外部网盘或第三方文件共享链接投递伪装 APK，诱导受害者绕过官方应用商店完成侧载安装。
2. 【阶段2·阶梯式高危权限连环索取】首启后分步申请设备管理器（Device Admin）、短信、通讯录、存储、相机以及核心的无障碍服务（Accessibility Service）权限，逐步接管设备控制面。
3. 【阶段3·录屏、假锁屏叠加与静默窃密】滥用 `MediaProjection` API 录制屏幕，通过高仿系统锁屏界面叠加层诱骗输入真实锁屏 PIN，同时拦截短信 OTP、采集 WhatsApp/Telegram 消息并静默拍摄前后摄像头照片。
4. 【阶段4·文件加密、触控阻断与勒索驻留】在低版本系统加密图片与文档并附加 `.enc` 后缀，新版增加 WebSocket C2、应用屏蔽与触控拦截叠加层，并强制弹出 Firebase 聊天框实施勒索谈判。

## 3. 核心要点提炼

- 将勒索软件（文件加密 + 触控阻断锁屏）与银行/监控间谍软件（`MediaProjection` 录屏 + 假锁屏 PIN 窃取 + 短信 OTP 拦截）融为一体，一机多榨。
- 在 Android 10+ 受分区存储（Scoped Storage）限制加密威力后，顺势将变现重心转向无障碍控屏、录屏窃密与触控阻断勒索，体现极强的版本适配性。
- 同时索取设备管理器、无障碍与录屏三大高危权限，是端侧组合权限图谱检测的高置信度特征。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态/安装前置风控）**：对非官方商店来源且同时声明 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、短信读取与录屏能力的侧载 APK 在安装前直接触发高危阻断。
- **HSDR（端侧运行时行为审计）**：监测同一侧载包在短时间内连续申请设备管理器与无障碍服务，并在后台触发 `MediaProjection` 录屏、全屏触控阻断叠加层或批量文件重命名（`.enc`）的行为链。
- **page-tagger（界面与话术语义识别）**：识别伪造系统锁屏 PIN 输入叠加层、触控锁死勒索页以及内嵌 Firebase 勒索对话窗口的异常 UI 模板。
- **3B Agent（端侧交互拦截与实时提示）**：3B Agent 在检测到非系统应用渲染全屏锁屏输入覆盖层或同时激活设备管理器与录屏服务时，立即强制降级悬浮窗层级并引导用户撤销设备管理器与无障碍授权。

## 5. 一手验证来源

- [ngCERT Advisory — Mantax Otax: New Android Hybrid Ransomware and Spyware Threat](https://cert.gov.ng/advisories/mantax-otax-new-android-hybrid-ransomware-and-spyware-threat)（收录日期：2026-12-08）
