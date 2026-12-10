# [事件] 巴西CriminalMW与WebDroid克隆Google Play商店钓鱼页诱导安装并借无障碍实施PIX自动转账案

* **攻击类型**：高危权限诱导（仿冒应用商店侧载诱导、Android 无障碍服务与悬浮覆盖层滥用、自动转账系统 ATS 金融欺诈）
* **活跃时间与地区**：2023年3月（GoatRAT）→ 2023年4月（FantasyMW）→ 2023年7月（CriminalMW）→ 2023年11月（注册 WebDroid 域名）→ 2024年1月30日–2月1日（巴西警方抓捕行动及团伙撤离、Cyble 2024年2月披露），延伸至 2026 年拉美持续活跃 · 巴西及拉美地区 · CriminalMW 定向覆盖 10 家巴西主流银行的 PIX 即时支付通道（前代 GoatRAT 覆盖 3 家、FantasyMW 覆盖 8 家），在 Telegram 以恶意软件即服务（MaaS）模式月租 5,000 雷亚尔（报告标注约 5,000 美元/月，另有日租 500 雷亚尔、周租 1,500 雷亚尔、双周 2,500 雷亚尔）；Zimperium 2026 年监测显示拉美 12 国共 21 个移动银行木马家族活跃针对 68 款银行与金融科技应用（其中 GoatRAT 活跃针对 7 款）。
* **涉事软件与样本**：恶意家族演化谱系 `GoatRAT` → `FantasyMW` → `CriminalMW`（Criminal Bot）→ `WebDroid`（同区域关联家族包括 PixPirate、BrasDex、PixBankBot）；核心开发者 `SickoDevZ`，关联运营者 `Flyn`、`Malino`、`Pereira`；代表伪装应用 `Calculadora`（包名 `biz.uea.xgn`），另售卖仿冒线上商城与 `SubwaySurf Pay`、`FlappyBird Pay` 等附加引流诱饵；仿冒商店下载链接 `hxxps://playstoreapp[.]fun/apps/app1702152151538.apk`；运营及 C2 基础设施 `criminalmw[.]fun`（含 `hvnc`、`api`、`apix` 等子域）、`bananasplit[.]shop`、`goatrat[.]com`、`droidweb[.]net`（含 `vnc`、`api` 子域）及 Pastebin/Rentry 动态 PIX 密钥托管页；目标覆盖 Banco do Brasil、CAIXA、PicPay、Mercado Pago、Bradesco、iti、C6 Bank、RecargaPay、PagBank、Inter&Co 共 10 款银行应用及 PIX 支付通道；涉及无障碍服务（AccessibilityService）、悬浮窗覆盖（Overlay）、短信及通话（SMS、`CALL_PHONE`）等高危权限；核心代表样本 SHA-256 为 `152b3cda192f092160c2f4eaa6d696d20f63cf27e3b479328d2f392891dce87a`（2024 年最新分析样本 `Calculadora`）与 `b2c99c8268764aa12f1a838e784360e48d9e6ad805b2927eec3d128a93ba3bb1`（集成 HVNC 样本）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MaaS 招租与仿冒商店落地页生成

* **行为序列与强迫交互**：
  1. 开发者 `SickoDevZ` 及关联成员 `Malino`、`Pereira`、`Flyn` 借助 Telegram 社区频道推广 CriminalMW 银行木马租赁服务，宣称无设备感染上限并支持实时查看盗刷日志与 PIX 限额识别。
  2. 团伙在管理后台内置「Page Generator（页面生成器）」，允许租户快速生成与 Google Play 官方商店高度一致的钓鱼下载页，并额外出售假冒网店及返现游戏诱饵工程（`SubwaySurf Pay`、`FlappyBird Pay`）用于前端引流。
  3. 2024年1月底至2月初巴西联邦警察及圣保罗警方开展抓捕行动后，团伙清空公开频道并将频道更名为 `"SAI POR SEGURANÇA"`，但社区群组继续面向既有客户运作，并借 `droidweb[.]net` 筹备以 `WebDroid` 品牌重启。
* **真实诱骗原话 / 界面文案**：

> **【Telegram 社区频道招租广告与运营简介原话】**
> * `"Criminal Malware - VÍRUS QUE LIMPA TODA CONTA BANCÁRIA"`（Criminal Malware——清空整个银行账户的病毒）
> * `"13. Página de download falsa IDENTICA AO PLAYSTORE"`（13. 与 Play Store 完全一致的虚假下载页面）
> * `"6. Caso a vítima não permita as permissões necessárias force-a a permitir através do painel"`（6. 若受害者未授予所需权限，可通过控制面板强制诱导其授权）
> * `"Ferramenta pra limpar conta bancária"`（清空银行账户的工具——运营者 Malino 的 Telegram 简介）

![阶段 1 实景（报告原图）：CriminalMW 在 Telegram 社区频道发布的招租广告，列明 10 家目标银行、仿冒 Play Store 下载页及强索权限功能](../../../../assets/report_screenshots/p1_perm/cyble-com-befd905daa_e8ecafb9.png)

![阶段 1 实景（报告原图）：团伙成员 Malino 的 Telegram 主页，简介直指清空银行账户工具并引流至 CriminalMW 频道](../../../../assets/report_screenshots/p1_perm/cyble-com-befd905daa_62cd95bf.png)

![阶段 1 实景（报告原图）：团伙成员 Pereira 的 Telegram 主页，公开关联 Criminal Malware Group 频道](../../../../assets/report_screenshots/p1_perm/cyble-com-befd905daa_8b34994e.png)

#### 阶段 2：仿冒 Google Play 商店页面诱导侧载安装

* **行为序列与强迫交互**：
  1. 受害者通过短链接、虚假网店或游戏诱饵跳转至由页面生成器搭建的仿冒 Google Play 钓鱼站点（如 `playstoreapp[.]fun`）。
  2. 钓鱼页面在视觉上高度仿冒官方商店应用详情页，降低受害者对非官方渠道的戒备，诱导其直接下载并侧载安装伪装为日常工具（如计算器 `Calculadora`）的恶意 APK。
* **真实诱骗原话 / 界面文案**：原文未披露仿冒 Google Play 页面内的具体按钮或提示逐字文案。

#### 阶段 3：端内强迫授权无障碍与悬浮窗权限

* **行为序列与强迫交互**：
  1. 恶意应用启动后先执行反模拟器环境检测，通过后与控制端建立 WebSocket 长连接并上报已安装应用列表。
  2. 若受害者未授予无障碍服务（AccessibilityService）或悬浮窗（Overlay）权限，攻击者通过管理面板下发远程指令，在受害者端反复拉起授权引导界面，强制诱导完成高危权限开启。
  3. 获得权限后，攻击者可按指令隐藏应用桌面图标，规避受害者排查与卸载。
* **真实诱骗原话 / 界面文案**：原文未披露端内权限弹窗的具体逐字文案（招租说明与样本行为证实其通过远控指令强制拉起无障碍与悬浮窗授权界面）。

#### 阶段 4：覆盖层遮蔽、静音控屏与 ATS 自动盗刷 PIX

* **行为序列与强迫交互**：
  1. 木马持续监控前台应用，在受害者打开 10 款目标巴西银行 App 之一时触发盗刷流程（亦可由攻击者通过面板主动拉起目标银行应用）。
  2. 确认设备已按远控指令进入静音模式以减少警觉后，立即渲染由 HTML 与正版银行官网 GIF 动图构建的覆盖层遮挡真实屏幕。
  3. 在覆盖层掩护下，木马同步从 Pastebin 等外部地址读取攻击者预设的 PIX 收款密钥，利用无障碍服务驱动 ATS 框架自动检测限额并完成本机 PIX 转账；新版亦集成基于 Janus WebRTC 的 HVNC 远控面板以实施实时设备接管，并滥用短信/通话权限辅助绕过验证。
  4. 转账完成后撤除覆盖层，并支持接收远控指令执行自卸载以清除终端痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露覆盖层或虚假推送通知的逐字文案（原文指出其通过 HTML 结合合法银行网站 GIF 伪装正常界面，并支持由面板下发自定义 Toast 提示与推送通知）。

---

### 真实样本静态逆向与代码对抗特征

* **环境检测与反分析演进**：早期变体使用 `rootbeer` 检测 Root 环境并配合自研模拟器检测逻辑；2024 年新版改用开源检测库（`Android emulator detector`）执行前置沙箱与模拟器规避，通过校验后方初始化网络回连。
* **权限扩展与双模控制架构**：相较早期仅依赖无障碍服务执行 ATS 的版本，新版在清单配置中扩展了短信、通话等高危权限，结合 WebSocket 远控指令集实现强制索权、目标应用拉起、静音控制、图标隐藏及自卸载，并引入基于 Janus WebRTC 的 HVNC 模块实现实时远程设备接管（DTO）。
* **动态配置解耦与新型覆盖层机制**：收款 PIX 密钥与客户端解耦，运行时动态从 Pastebin/Rentry 公共文本托管服务拉取以支持随时替换；界面遮罩由早期打包在 APK 资源目录中的静态图片演进为内嵌 HTML 并动态加载正版银行官网 GIF 动图，用于在 ATS 自动操作期间高度伪装加载态并遮蔽受害者视线。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Fate of the CriminalMW Group and WebDroid Rebranding Targeting Brazilian PIX via Fake Play Store - Cyble](https://cyble.com/blog/the-fate-of-the-criminalmw-group-endgame-or-a-new-rebranding-journey)
  * [Mobile Fraud in 2026: GoatRat, PixBankBot & ATS Malware Targeting Mobile Banking in LATAM - Zimperium](https://zimperium.com/blog/mobile-fraud-in-2026-malware-is-actively-targeting-mobile-banking-apps-in-latam)
