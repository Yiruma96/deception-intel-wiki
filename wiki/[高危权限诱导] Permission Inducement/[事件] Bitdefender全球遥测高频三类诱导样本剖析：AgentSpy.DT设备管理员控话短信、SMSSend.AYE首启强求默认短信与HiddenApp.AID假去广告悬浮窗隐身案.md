---
title: "[事件] Bitdefender全球遥测高频三类诱导样本剖析：AgentSpy.DT设备管理员控话短信、SMSSend.AYE首启强求默认短信与HiddenApp.AID假去广告悬浮窗隐身案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-01"
hop: "Hop-110A"
ui_self_check: "伪装广告拦截器的HiddenApp.AID首启索要“显示在其他应用上层”后瞬间隐藏图标，SMSSend.AYE首次运行即弹窗诱骗设为默认短信应用，AgentSpy.DT则解密模块索要设备管理员与电话短信全权。"
---

# [事件] Bitdefender全球遥测高频三类诱导样本剖析：AgentSpy.DT设备管理员控话短信、SMSSend.AYE首启强求默认短信与HiddenApp.AID假去广告悬浮窗隐身案

## 0. §四.4 界面诱骗一句话自检
> 伪装广告拦截器的HiddenApp.AID首启索要“显示在其他应用上层”后瞬间隐藏图标，SMSSend.AYE首次运行即弹窗诱骗设为默认短信应用，AgentSpy.DT则解密模块索要设备管理员与电话短信全权。

## 1. 事件摘要与核心载体
Bitdefender 面向企业安全团队发布的连续两期月度移动威胁遥测简报，系统归纳了长期霸榜全球安卓真实感染 Top 10 的三类高危权限诱导代表家族：`AgentSpy.DT` 在安装后释放加密模块并诱导授予设备管理员（`Device Admin`）权限与电话、短信管理权，建立持久 C2 通道上传全量敏感信息；`SMSSend.AYE` 在首次启动瞬间即向用户弹出系统角色切换窗，诱导将其注册为**默认短信应用（`Default SMS application`）**以全量拦截并外传收发短信；`HiddenApp.AID` 则精准冒充广受欢迎的广告拦截工具（Adblock），首次运行要求授予**悬浮窗叠加权限（`Display on top of other apps`）**，得手后立即从桌面启动器隐身并在用户正常使用手机时持续霸屏投送侵扰式广告；同期上榜的 `Marcher.AR` 还伪装 Play 商店应用诱导无障碍记录按键并启动 VNC 录屏。

## 2. 端侧交互行为链（4 阶段）
1. **L0 热门刚需工具（去广告/商店/快递）高仿伪装**：以 `Adblock`、正版 Play 应用或快递工具名义吸引普通用户下载侧载或重打包 APK。
2. **L1 首启单刀直入精准索权**：`SMSSend.AYE` 首屏弹默认短信确认框；`HiddenApp.AID` 借“启用全局拦截层”索要悬浮窗权限；`AgentSpy.DT` 诱开设备管理员与通话短信权限。
3. **L2 获权即隐身逃避手动清理**：拿到悬浮窗或设备管理员后立刻隐藏桌面启动图标，使受害者难以在主屏定位卸载入口。
4. **L4 短信全量转发、全屏霸屏与VNC录屏变现**：全量外泄双向短信与验证码、持续弹出全屏广告或借助无障碍与 VNC 监控敏感金融操作。

## 3. 权威披露原话与界面诱骗信号
> 全球端侧 Top 10 遥测长期印证，设备管理员防卸载、首启抢占默认短信角色以及借“去广告”话术骗取悬浮窗后立即隐藏图标，是最具规模杀伤力的三类经典安卓权限诱导范式。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：建立针对“无真实本地过滤规则的伪 Adblock 申请 `SYSTEM_ALERT_WINDOW`”以及“非通信类应用首屏拉起 `ROLE_SMS`”的规则矩阵。
- **page-tagger（页面打标）**：对以“去广告/拦截弹窗”为由请求悬浮窗权限却无合法规则引擎的伪工具页给出隐身流氓软件风险提示。
- **HSDR + 3B Agent**：监控应用获得悬浮窗或默认短信权限后立即隐藏桌面图标的异常序贯行为，并自动在通知栏置顶展示“异常隐身应用管理入口”。

## 5. 权威一手信源
- [Bitdefender Threat Debrief (Jan 2024): AgentSpy.DT Device Admin, HiddenApp.AID Fake Adblock Overlay & Marcher.AR VNC - Bitdefender](https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-threat-debrief-january-2024)
- [Bitdefender Threat Debrief (Feb 2023): SMSSend.AYE First-Run Default SMS Consent & Banker.ACI Trojanized Banking Apps - Bitdefender](https://www.bitdefender.com/en-us/blog/businessinsights/bitdefender-threat-debrief-february-2023)
