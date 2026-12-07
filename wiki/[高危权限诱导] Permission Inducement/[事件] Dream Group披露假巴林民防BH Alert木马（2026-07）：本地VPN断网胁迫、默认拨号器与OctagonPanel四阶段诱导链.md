# [事件] Dream Group 披露假巴林民防 BH Alert 木马（2026-07）：本地 VPN 断网胁迫、默认拨号器与 OctagonPanel 四阶段诱导链

- **追踪批次**：`Hop-171A`
- **涉及地区**：中东（巴林，仿冒民防与 UNDRR 紧急预警应用）
- **披露/更新时间**：2026-07-20
- **§0 准入自检**：满足 §0 准入要求：聚焦 Dream Group 披露的四阶段假民防应用 "BH Alert"，完整串联紧急预警伪装、本地 VPN 断网胁迫、未知来源二次侧载、默认拨号器角色（Default dialer）及短信/通讯录/通知全套权限状态机。

## 1. 机制与诱骗面综述

2026 年 7 月 20 日，Dream Group 披露了一起针对中东地区、伪装为巴林民防部门及联合国减灾署（UNDRR）官方紧急预警应用 **“BH Alert”** 的四阶段安卓间谍木马链（最终加载 **OctagonPanel / Ward RAT**）。该样本将多项高危权限诱导手段串联为精密状态机：首阶段强制安装器先以紧急预警名义索取 VPN 与未知来源安装权限，并刻意利用本地 VPN 阻断设备大部分正常网络流量制造“不完成配置即断网”的胁迫感；随后静默释放嵌套二阶段 APK，逐页引导受害者授予**默认拨号器角色（Default dialer）**、通讯录、短信收发与通知权限，并在跳转系统设置期间借助 `TreeInspector.suspend` 暂缓激进 UI 监控以避免触发系统冲突。

## 2. 端侧四阶段交互链

1. 阶段 1（应急预警高紧迫度诱骗）：仿冒官方民防与防灾预警应用 “BH Alert”，借灾害警报与生命安全紧迫话术促使受害者侧载并打开首阶段 RC4 加壳安装器。
2. 阶段 2（本地 VPN 断网胁迫与未知来源放行）：安装器请求激活本地 VPN 并要求允许未知来源安装，随即主动拦截设备常规应用流量令手机看似“断网”，迫使受害者返回安装流程完成隐藏 `payload.base` 二阶段 APK 安装。
3. 阶段 3（默认拨号器与全量通信权限状态机）：二阶段 OctagonPanel / Ward RAT 逐项跟踪系统设置页返回状态，依次诱导授予默认拨号器角色、`READ_CONTACTS`、短信收发与通知权限，期间短暂挂起 UI 探测避免干扰系统设置页。
4. 阶段 4（前台服务常驻与伪装网页兜底）：全部权限闭环完成后，界面展示隐藏的诱饵 WebView 伪装正常预警信息，同时后台拉起 `WardForegroundService` 与 `ServiceWatchdog` 实现持续窃听。

## 3. 核心要点提炼

- 本地 VPN 断网胁迫实战样本：不再把 VPN 仅用于流量代理，而是作为“切断其他应用联网以逼迫用户完成后续授权”的交互式胁迫工具。
- 默认拨号器角色高危联动：同时拿下默认拨号器、短信与通讯录，使恶意应用全面接管通话与短信信道。
- 设置页状态机精细化：`TreeInspector.suspend` 在跨系统设置页切换时主动避让系统 UI 校验，显著降低崩溃与暴露概率。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：建立“低信誉侧载包激活 `VpnService` 阻断第三方流量 + 紧随拉起未知来源安装第二个 APK + 连续索取 `ROLE_DIALER` 与 SMS/Contacts 权限”的强胁迫链拦截图谱。
- **HSDR（高敏权限动态收敛）**：对非专业安全/运营商应用申请默认拨号器角色（`ROLE_DIALER`）及无真实远端出口的本地黑洞 `VpnService` 实施强告警与一键熔断。
- **page-tagger**：识别仿冒政府应急预警/防灾通告的侧载安装引导页以及“不授权无法恢复网络/接收警报”类胁迫弹窗。
- **3B Agent**：串联本地 VPN 异常断流、二阶段 APK 释放与多步设置页状态机跳转，在默认拨号器授予前直接阻断。

## 5. 一手验证来源

- [How a Fake Bahrain Civil-Defense App Turns a Phone Into a Listening Post - Dream](https://dreamgroup.com/blog/how-a-fake-bahrain-civil-defense-app-turns-a-phone-into-a-listening-post)
