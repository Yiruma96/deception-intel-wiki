# [事件] ThreatFabric披露Herodotus安卓银行木马（2025-10）：专属Dropper绕过受限设置并首创模拟人类节奏对抗行为生物识别

- **追踪批次**：`Hop-162A`
- **涉及地区**：欧洲/拉美（意大利、巴西）
- **披露/更新时间**：2025-10
- **§0 准入自检**：ThreatFabric 2025-10-28首发披露Brokewell关联新型Android设备接管银行木马Herodotus（运营代号K1R0，活跃于意大利与巴西）：通过短信钓鱼投递专属Dropper绕过Android 13+受限设置，自动拉起核心载荷并跳转无障碍设置页催促开启，更首次在无障碍远控中引入模拟人类输入节奏以绕过银行行为生物识别检测（A1+A2）。

## 1. 机制与诱骗面综述

依据ThreatFabric 2025年10月28日发布的《New Android Malware Herodotus Mimics Human Behaviour to Evade Detection》报告：Herodotus（与Brokewell存在代码拼合关联，已以MaaS形式在地下论坛招募代理）主要通过SMiShing短信钓鱼引导受害者下载作者自研专属Dropper。该Dropper专门用于绕过Android 13+对侧载应用启用无障碍服务的受限设置（Restricted Settings）拦截；核心载荷安装后立即自启并强制跳转系统无障碍设置页面，催促受害者开启无障碍权限。其最具前瞻性的对抗升级在于：传统无障碍自动转账脚本因点击与打字间隔过于机械常被银行行为生物识别风控拦截，而Herodotus专门在远控输入环节加入拟人化延迟与操作节奏模拟，企图在设备接管（DTO）期间骗过金融端行为风控。

## 2. 端侧四阶段交互链

1. 受害者收到短信钓鱼链接，被诱导侧载安装Herodotus专属Dropper APK → 2. Dropper利用原生安装会话机制绕过Android 13+受限设置限制，静默安装并自动拉起Herodotus核心载荷 → 3. 核心载荷立即打开系统无障碍服务设置页并叠加引导文案催促用户启用 → 4. 夺取无障碍控制权后，木马以拟人化节奏执行输入、点击与金融转账操作，试图规避银行端行为生物识别检测

## 3. 核心要点提炼

> Herodotus通过“专属Dropper绕过A2受限设置 + 无障碍远控拟人化操作节奏”直击金融端行为生物识别风控软肋，倒逼端侧在权限源头而非仅靠交易行为特征实施拦截。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应重点查杀无独立业务功能、专司绕过受限设置拉起二级APK的SessionInstaller Dropper；HSDR需在系统层直接监测非白名单无障碍服务调用`dispatchGesture`/`performAction`注入金融输入事件（无论其延迟多么拟人，底层输入源标记仍与真实硬件触摸截然不同）并即时阻断。

## 5. 一手验证来源

- [New Android Malware Herodotus Mimics Human Behaviour to Evade Detection - ThreatFabric](https://www.threatfabric.com/blogs/new-android-malware-herodotus-mimics-human-behaviour-to-evade-detection)
