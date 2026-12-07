# [事件] Broadcom 赛门铁克通报 Hagaseca THost9 多阶段安卓远控（2026-09）：滥用无障碍自动化、暴露 ADB 与 Redroid 容器接管链

- **追踪批次**：`Hop-185A`
- **涉及地区**：全球（暴露 ADB 端口的 Android 终端与 Redroid 云手机容器）
- **披露/更新时间**：2026-09-16
- **§0 准入自检**：符合 §0：官方企业安全通告披露 Hagaseca 集群下的 THost9 多阶段 Android 远控加载器，通过前台服务驻留与滥用 Android 无障碍设置实现端侧自动化交互，解包二阶段全能 RAT 夺取完全管理控制权。

## 1. 机制与诱骗面综述

2026 年 9 月 16 日，Broadcom（Symantec）发布针对 Hagaseca 恶意集群核心载荷 THost9 的官方防护通告。通告指出，THost9 既瞄准公网暴露 ADB 端口的真机与容器化 Redroid 云手机环境，也在落地后依托专用加壳加载器隐藏核心逻辑：首阶段 APK 借助前台服务维持持久化并滥用 Android 无障碍服务（Accessibility Settings）实现设备交互自动化，随后解包执行二阶段多功能远控木马（RAT），赋予攻击者远程命令执行、敏感数据外传、网络隧道转发及动态模块安装等全套控制能力。

## 2. 端侧四阶段交互链

1. **入口渗透（暴露 ADB / 容器环境与加壳加载器落地）**：攻击者利用暴露的 ADB 服务或侧载渠道投放经过专用加壳混淆的 THost9 首阶段 APK 加载器。
2. **前台服务保活与无障碍自动化接管**：首阶段组件规避静态查杀，通过前台服务维持常驻并滥用 Android 无障碍设置自动化完成端侧权限放行与界面交互。
3. **二阶段全能 RAT 动态解包执行**：在取得稳定运行环境后，加载器动态解密并执行二阶段远控载荷，建立完全管理控制权。
4. **命令执行、隧道穿透与模块扩展**：攻击者经由二阶段 RAT 远程下发 Shell 指令、窃取数据、搭建网络代理隧道并按需动态下发新功能模块。

## 3. 核心要点提炼

- **真机与 Redroid 云手机容器双端通吃**：暴露的 ADB 接口使云端批量托管的 Android 实例与个人调试设备同步沦为跳板。
- **加壳首阶段加载器 + 二阶段全能 RAT 分离架构**：有效削弱单一静态哈希查杀，需结合运行时动态解包与无障碍异常行为联动检测。
- **明确赛门铁克端网联合检出基线**：对应 `AdLibrary:Generisk`、`Android.Reputation.2` 与 `AppRisk:Generisk` 规则及 WebPulse 恶意域名拦截。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（静态与图谱规则）**：排查设备与 Redroid 容器是否对外暴露 ADB 端口，同步接入 THost9 加壳加载器特征与已知关联域名/IP 黑名单。
- **HSDR（高危行为动态审计）**：监测非系统应用在后台动态解包执行加密 DEX 载荷并伴随无障碍服务自动化操作、异常出站网络隧道建立的行为。
- **page-tagger（端侧界面意图分类）**：在端侧识别可疑加壳应用诱导开启无障碍或常驻前台伪装服务的界面提示。
- **3B Agent（端侧多模态语义研判）**：结合 ADB 异常接入记录、加壳动态加载二阶段 RAT 与无障碍自动化操控上下文，立即判定为 Hagaseca THost9 入侵并隔离。

## 5. 一手验证来源

- [Hagaseca THost9 - a multi-stage Android RAT Loader - Broadcom Symantec](https://www.broadcom.com/support/security-center/protection-bulletin/hagaseca-thost9-a-multi-stage-android-rat-loader)
