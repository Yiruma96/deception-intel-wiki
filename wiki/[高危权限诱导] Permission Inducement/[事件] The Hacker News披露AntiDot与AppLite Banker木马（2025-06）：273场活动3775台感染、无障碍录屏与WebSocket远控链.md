# [事件] The Hacker News 披露 AntiDot 与 AppLite Banker 木马（2025-06）：273 场活动 3,775 台感染、无障碍录屏与 WebSocket 远控链

- **追踪批次**：`Hop-173A`
- **涉及地区**：全球（PRODAFT 追踪 `LARVA-398`，覆盖 273 场多语种活动）
- **披露/更新时间**：2025-06-19
- **§0 准入自检**：满足 §0 准入要求：聚焦 PRODAFT 披露的商业化安卓银行木马 AntiDot（变种 AppLite Banker），还原求职/恶意广告三阶段钓鱼分发、无障碍+`MediaProjection` 录屏、WebSocket 实时双向远控及覆盖/NFC 盗刷链。

## 1. 机制与诱骗面综述

2025 年 6 月 19 日，The Hacker News 援引瑞士安全厂商 PRODAFT 的研报，深度揭露由经济动机团伙 **`LARVA-398`** 以 MaaS 模式运营的安卓木马 **AntiDot**（更新变种亦称 **AppLite Banker**）。遥测显示，至少 11 台活跃 C2 服务器已通过 **273 场按语种定向筛选的钓鱼/恶意广告活动**感染了超过 **3,775 台设备**。AntiDot 在地下论坛以“三合一”工具兜售，核心整合了无障碍服务滥用、`MediaProjection` 实时屏幕录制、短信拦截、银行假登录覆盖层、击键记录以及基于 WebSocket 的低延迟双向远控与 NFC 窃密。

## 2. 端侧四阶段交互链

1. 阶段 1（按语种定向投放与求职诱饵）：经由恶意广告网络或定制化求职/服务钓鱼页按受害者语言筛选目标，诱导通过三阶段安装流程侧载商业加壳的 AntiDot APK。
2. 阶段 2（无障碍与 `MediaProjection` 双权突破）：启动后诱导受害者开启无障碍服务，并借无障碍模拟点击辅助确认 `MediaProjection` 录屏权限及短信读取权限。
3. 阶段 3（WebSocket 实时双向远控与覆盖）：建立持久化 WebSocket 长连接供操作员实时查看屏幕、下发银行登录覆盖页并同步记录击键与 OTP。
4. 阶段 4（金融与 NFC 资产变现）：利用实时画面与窃取的凭据/验证码，直接接管受害者金融与第三方应用完成未授权转账或 NFC 欺诈。

## 3. 核心要点提炼

- 规模化 MaaS 基础设施：273 场活动、3,775 台受控设备与商业加壳混淆表明 AntiDot 已形成高度成熟的地下分发与运营体系。
- WebSocket 实时交互特征：相比传统轮询式 HTTP C2，WebSocket 长连接使录屏画面回传与无障碍远程点击几乎零延迟。
- 商业加壳对抗静态扫描：核心 Java 载荷经商业加壳器深度混淆，迫使检测重心前移至安装诱导页与运行期权限行为链。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：关联“加壳侧载应用索取无障碍 + 自动确认 `MediaProjection` 录屏 + 建立持续 WebSocket 外连并叠加金融覆盖层”的实时远控图谱。
- **HSDR（高敏权限动态收敛）**：对非会议/录屏类侧载应用触发 `MediaProjection` 弹窗时禁止无障碍服务自动点击“立即开始”，并加强后台 WebSocket 异常长连接管控。
- **page-tagger**：识别求职诱饵下载页、三阶段侧载安装引导页以及叠加于合法金融应用之上的高仿登录注入层。
- **3B Agent**：结合多阶段加壳落盘特征、无障碍自点录屏弹窗与实时双向流量异常，在凭据外传前直接阻断。

## 5. 一手验证来源

- [New Android Malware Surge Hits Devices via Overlays, Virtualization Fraud, and NFC Theft - The Hacker News](https://thehackernews.com/2025/06/new-android-malware-surge-hits-devices.html)
