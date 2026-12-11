# [事件] 趋势科技通告Google Play 14款DawDropper工具与VPN伪装App（2025-07）：投递Coper与Octo银行木马控屏链

* **攻击类型**：官方应用商店伪装投递（Dropper） · 银行木马设备接管与金融窃密
* **活跃时间与地区**：报告配图披露涉事伪装应用上架时间跨越 2021 年 5 月至 2022 年 7 月（趋势科技帮助中心安全通告 `tmka-11104` 持续维护更新）· 全球 Android 用户 · 共确认 14 款含 DawDropper 的恶意应用
* **涉事软件与样本**：恶意家族 `DawDropper`（二阶段投递 `Coper` 与 `Octo` 银行木马）；官方商店伪装应用列表（14 款）：`Call Recorder APK`、`Rooster VPN`、`Super Cleaner – hyper & smart`、`Document Scanner – PDF Creator`、`Universal Saver Pro`、`Eagle photo editor`、`Call recorder pro+`、`Extra Cleaner`、`Crypto Utils`、`FixCleaner`、`Just In: Video Motion`、`Lucky Cleaner`、`Simpli Cleaner`、`Unicc QR Scanner`（配图另录有同期关联应用 `Document Scanner PRO`、`Conquer Darkness`）；原文未披露包名与文件哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以高频实用工具与 VPN 伪装上架官方商店

* **行为序列与强迫交互**：
  1. 攻击者将 `DawDropper` 封装为通话录音、文档与二维码扫描、系统清理、图片/视频处理及 VPN 等日常效率与工具类应用，分批上架 Google Play 官方商店。
  2. 受害用户基于官方商店信任背书搜索并安装相关实用应用（其中 `Unicc QR Scanner` 曾因分发 `Coper` 银行木马被标记为恶意应用）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：潜伏于 Google Play 的 DawDropper 系列伪装工具与 VPN 应用图标及上架时间分布](../../../../assets/report_screenshots/p1_perm/helpcenter-trendmicro-co-5dbc5dd2e4_e720ccc8.png)

#### 阶段 2：借第三方云服务绕过审查并投递二阶段银行木马

* **行为序列与强迫交互**：
  1. 涉事应用在运行后借助第三方云服务绕过 Google Play 商店的安全检测机制。
  2. 随后向受感染 Android 设备下发并部署 `Coper`、`Octo` 等高危二阶段银行木马。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：设备行为监控与通信/界面控制接管

* **行为序列与强迫交互**：
  1. 恶意程序在受害手机上建立持久驻留，持续监控并追踪用户端内操作活动。
  2. 全面接管短信服务、通讯录与通话通信，并通过 `Octo` 等载荷获得设备屏幕录制与远程控制能力，可擅自篡改浏览器配置、壁纸与锁屏，甚至未经同意启动第三方应用或强制设备重启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：金融凭据窃取与账户欺诈盗刷

* **行为序列与强迫交互**：
  1. 恶意程序在后台运行脚本，针对手机银行及金融应用窃取用户名、登录密码与 PIN 码等核心凭证。
  2. 攻击者综合利用窃取的金融凭据、拦截的短信通信及远程控屏能力，直接操控受害设备实施欺诈交易与银行账户资金盗窃。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DawDropper targeting Android devices notice - Trend Micro Help Center](https://helpcenter.trendmicro.com/en-us/article/tmka-11104)
