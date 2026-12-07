# [事件] Protos Labs剖析Sturnus安卓银行木马（2025-11）：无障碍穿透加密聊天读取明文、黑屏叠加转账与设备管理器防卸载链

- **追踪批次**：`Hop-162A`
- **涉及地区**：全球
- **披露/更新时间**：2025-11
- **§0 准入自检**：Protos Labs 2025-11-22威胁情报报告（交叉核验ThreatFabric首发样本）系统拆解Sturnus安卓银行木马：借无障碍服务直接读取WhatsApp/Telegram/Signal端到端加密聊天明文界面，结合黑屏叠加层隐藏实时VNC欺诈转账，并启用设备管理器（Device Admin）实现强抗卸载持久化（A1+A3+A5+A6）。

## 1. 机制与诱骗面综述

依据Protos Labs 2025年11月22日发布的《Sturnus Android Banking Trojan: Analysis, IOCs, & Mitigation》情报报告（证实关键恶意APK样本并关联AS48282基础设施）：Sturnus将四大高危权限与UI诱骗能力深度串联——首先诱导用户开启无障碍服务，不仅可接管UI与记录击键，更直接从屏幕节点树中读取WhatsApp、Telegram与Signal解密渲染后的端到端加密聊天明文；其次在发起银行盗刷时通过全屏黑屏遮罩或伪造界面完全遮蔽受害者视线，同时借VNC远程流与UI树控制通道静默执行转账；最后诱导激活设备管理器（Device Administrator）并配合无障碍防卸载拦截，阻止受害者进入设置页取消权限或卸载木马。

## 2. 端侧四阶段交互链

1. 受害者受社工诱导侧载安装Sturnus恶意APK，并在引导提示下依次授予无障碍服务、悬浮窗与设备管理器（Device Admin）权限 → 2. 无障碍服务常驻后台实时抓取WhatsApp/Telegram/Signal等端到端加密通讯应用的屏幕明文对话及金融验证码 → 3. 攻击者发现高价值金融会话后，启动黑屏遮罩/伪造系统界面隐藏真实屏幕，通过VNC与UI树指令在后台静默发起银行转账 → 4. 受害者察觉异常尝试卸载或关闭权限时，Sturnus依靠设备管理器锁止与无障碍自动点击返回键强行阻挠清理

## 3. 核心要点提炼

> Sturnus以“无障碍读取端到端加密IM明文 + 黑屏遮罩VNC盗刷 + Device Admin防卸载”形成A1/A3/A5/A6四维闭环，显著抬高事后处置难度。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需在检测到无障碍服务并发读取加密IM节点树、拉起纯黑全屏遮罩或拦截系统卸载设置页（自动点返回）时立即熔断；企业与个人设备应严控侧载并限制非合规应用激活Device Admin与无障碍服务；3B Agent应对同时索要无障碍+设备管理器权限的新装App触发最高级阻断。

## 5. 一手验证来源

- [Sturnus Android Banking Trojan: Analysis, IOCs, & Mitigation - Protos Labs](https://www.protoslabs.io/resources/threat-intelligence-report-sturnus-android-banking-trojan)
