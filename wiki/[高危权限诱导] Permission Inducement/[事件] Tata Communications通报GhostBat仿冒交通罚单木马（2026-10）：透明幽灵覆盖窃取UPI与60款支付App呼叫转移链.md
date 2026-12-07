# [事件] Tata Communications 通报 GhostBat 仿冒交通罚单木马（2026-10）：透明幽灵覆盖窃取 UPI 与 60 款支付 App 呼叫转移链

- **追踪批次**：`Hop-180A`
- **涉及地区**：印度（政务交通与 BFSI 金融支付生态）
- **披露/更新时间**：2026-10-27
- **§0 准入自检**：符合 §0：完整包含仿冒 mParivahan/eChallan 交通罚单短信钓鱼侧载、滥用无障碍服务部署透明“幽灵覆盖层（Ghost Overlay）”窃取 Google Pay/MobiKwik 真实输入 PIN、监控 60 款支付 App 及呼叫转移劫持链。

## 1. 机制与诱骗面综述

2026 年 10 月 27 日，Tata Communications 发布周度威胁情报通告，披露在印度政企与金融支付生态活跃的新型 Android 木马 GhostBat。该木马通过仿冒印度官方交通与违章查询应用 `mParivahan` 与 `eChallan` 的短信钓鱼（Smishing）诱导侧载安装。获授无障碍服务权限后，GhostBat 采用极具隐蔽性的透明“幽灵覆盖层（Ghost Overlay）”技术，直接贴合在正版 Google Pay、MobiKwik 等支付界面之上无痕截获用户输入的真实 UPI PIN 码；同时内置独立击键监控模块瞄准 60 款银行、UPI、钱包与金融科技应用，并配合 Firebase 动态配置下发、短信收割与呼叫转移（Call Forwarding）操控彻底拦截银行风控验证。

## 2. 端侧四阶段交互链

1. **入口诱骗（`mParivahan` / `eChallan` 违章罚单短信钓鱼）**：攻击者群发伪造交通违章罚单短信，附带恶意下载链接诱导受害者侧载仿冒官方政务查询 App 的 APK。
2. **权限接管与 Firebase 动态拉取**：安装后应用引导开启 `AccessibilityService`、短信与通话/呼叫转移相关权限，并连接 Firebase 动态拉取最新目标清单与控制配置。
3. **透明幽灵覆盖与 60 款支付 App 击键监听**：当受害者打开正版 Google Pay、MobiKwik 等支付工具时，GhostBat 在前台无感叠加透明 Ghost Overlay 窃取真实 UPI PIN；独立击键模块同步监控 60 款银行、UPI 与钱包应用中的 PIN 类敏感输入。
4. **短信收割与呼叫转移静默截断核验**：木马同步窃取 OTP 验证码并篡改设备呼叫转移设置，将银行人工核验电话暗中转接至攻击者号码，掩护后续 UPI 与网银盗刷。

## 3. 核心要点提炼

- **透明“幽灵覆盖层”消除假页面视觉破绽**：受害者看到的完全是正版 Google Pay/MobiKwik 原生界面，输入动作却被透明悬浮层与无障碍服务无缝窃取。
- **精准打击印度高频政务 + UPI 支付双场景**：以 `mParivahan`/`eChallan` 违章缴费恐吓作为高转化诱饵，直指 60 款本土银行与 UPI 支付应用。
- **呼叫转移操控补齐语音风控盲区**：同步窃取短信与劫持来电转发，使短信 OTP 与银行语音外呼核验双双失守。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：建立仿冒 `mParivahan`/`eChallan` 交通政务名称的非官方侧载 APK 拦截基线，提取透明全屏覆盖层与 USSD/呼叫转移操控代码特征。
- **HSDR（高危行为动态审计）**：拦截第三方应用在 UPI/银行 PIN 输入页上方叠加透明触摸监听层（`FLAG_WATCH_OUTSIDE_TOUCH` / 透明 `TYPE_APPLICATION_OVERLAY`），并告警后台静默发起呼叫转移 USSD 拨号指令。
- **page-tagger（端侧界面意图分类）**：在短信链接与下载落地页识别伪造交通违章查缴诱导页，在端内拦截非官方政务应用索取无障碍与通话管理权限的引导弹窗。
- **3B Agent（端侧多模态语义研判）**：结合“违章查询伪装应用 + 监控 60 款支付 App + 篡改呼叫转移”强语义冲突，判定为 GhostBat 支付窃密木马并即刻阻断。

## 5. 一手验证来源

- [Weekly Threat Intelligence Advisory (27 October 2026) - GhostBat Android Malware - Tata Communications](https://www.tatacommunications.com/hubfs/library/threat-advisory/documents/threat-intelligence-advisory-27-october-2026.pdf)
