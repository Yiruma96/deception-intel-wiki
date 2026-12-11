# [事件] ThreatFabric披露Xenomorph安卓银行木马（2022-02）：Gymdrop伪装清理应用借无障碍自动授权与WebView叠加劫持56家欧洲银行链

* **攻击类型**：高危权限诱导 / Android 银行木马（涉及官方商店投放器伪装上架、无障碍服务高频诱权与自动提权、金融应用 WebView 覆盖层钓鱼及双因素通知/短信拦截）
* **活跃时间与地区**：2021年11月首次观测 `Gymdrop` 投放器家族，2022年2月6日涉事应用更新至 v3.2，2022年2月15日由 ThreatFabric 公开披露 · 重点针对西班牙、葡萄牙、意大利与比利时等欧洲地区 · `Fast Cleaner` 在 Google Play 官方商店累计安装量超 50,000 次，盯防 56 家欧洲主流银行及多款加密货币钱包、支付工具与邮箱客户端
* **涉事软件与样本**：恶意家族 `Xenomorph`（与 `Alien` / `Cerberus` 存在明显代码同源迹象）；由 `Gymdrop` 投放器伪装上架 Google Play（开发者名 `ilzeeva4`，应用名 `Fast Cleaner`，v3.2，5.8MB）；同一后台服务器另按条件分发 `Alien.A` 与 `ExobotCompact.D`：
  * 代表样本（均伪装为 `Fast Cleaner`）：`com.census.turkey`（SHA-256: `64c0f71d9c903f7b22a193a7844ea98a5f9db62b4dcc139f75f6d9698645f369`）、`com.laundry.vessel`（SHA-256: `76e9359cfa98bb326f544577394b007132db63fd19fedde73a76162744b93c6f`）、`com.tip.equip`（SHA-256: `2d6f26c16d29d4e68ece44e3ac558cd557d906684ee1a546ea982e7a64ddf0ce`）、`com.spike.old`（SHA-256: `2877b27f1b6c7db466351618dda4f05d6a15e9a26028f3fc064fa144ec3a1850`）
  * C2 基础设施：主控 `simpleyo5[.]tk`，备用 `simpleyo5[.]cf`、`art12sec[.]ga`、`kart12sec[.]gq`，覆盖层服务 `homeandofficedeal[.]com`
  * 核心滥用权限：`AccessibilityService`（无障碍服务）、悬浮窗覆盖、通知监听及短信读取权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店伪装清理工具引流与多家族动态投放

* **行为序列与强迫交互**：
  1. 攻击者通过 `Gymdrop` 投放器家族在 Google Play 上架伪装系统优化工具 `Fast Cleaner`（开发者 `ilzeeva4`），以清理冗余垃圾、省电降温与加速手机为卖点规避商店静态审核，吸引超 50,000 次官方安装。
  2. 投放器安装后从远端服务器拉取下发配置；该基础设施根据触发条件动态返回不同金融木马，除既有 `Alien.A` 及重新活跃的 `ExobotCompact.D`（伪装为 Google Play、Chrome 或银行应用）外，还会向目标设备投递全新载荷 `Xenomorph`。
* **真实诱骗原话 / 界面文案**：

> **【Google Play 伪装应用商店详情页文案（报告实景截图原文）】**
> * 英语原话：`"Fast Cleaner"` / `"Fast Cleaner: Battery Saver & Phone Booster"`（快速清理器：省电工具与手机加速器）

![阶段 1 实景（报告原图）：Gymdrop 投放器伪装为 Fast Cleaner 上架 Google Play 的详情页，累计下载超 50,000 次](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-4c93f76f37_86bb9ad1.png)

![阶段 1 实景（报告原图）：与 Xenomorph 共用同一 Gymdrop 投放基础设施同步分发的 ExobotCompact.D 伪装样本清单](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-4c93f76f37_9b4689a3.png)

#### 阶段 2：复用 HTML 引导页持续施压诱授无障碍并自动提权

* **行为序列与强迫交互**：
  1. `Xenomorph` 落地启动后，加载与 `Alien` 及多款银行木马同源的 HTML 引导界面，持续反复向受害者索取无障碍服务（`AccessibilityService`）权限。
  2. 一旦受害者授权无障碍服务，木马立即借自动化点击自行授予运行所需的其余高危权限（包括悬浮窗、通知与短信相关权限），并在后台静默驻留与阻断用户卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：目标清单回传与金融 WebView 覆盖层钓鱼窃密

* **行为序列与强迫交互**：
  1. 获权后，木马首先向 C2 注册并回传设备 SDK、型号、IMEI、通讯录及已安装应用清单，按匹配结果仅拉取设备上实际存在的目标应用覆盖层资源（涵盖西班牙、葡萄牙、意大利、比利时 56 家银行，以及 Binance、Coinbase、PayPal、Gmail、Outlook 等通用与加密服务）。
  2. 无障碍引擎持续监听系统窗口状态变更事件；当检测到受害者打开目标银行或加密钱包时，即时拉起启用 JavaScript 与本地桥接接口的 WebView 覆盖层，仿冒正版登录界面诱骗受害者输入个人身份信息（PII）与账号密码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：短信与通知双因素拦截及账户凭据收割

* **行为序列与强迫交互**：
  1. 与覆盖层并行，木马借助无障碍事件监控通知栏变更并配合短信拦截能力，静默截取银行下发的一次性动态验证码（2FA/OTP），结合已窃账号凭据交由攻击者完成账户接管与资金欺诈。
  2. 此外，其无障碍日志引擎已全面记录设备交互事件（点击、长按、选中、聚焦等），虽然首批观测版本仅存于本地日志尚未全量回传，但已预留了向键盘记录与半自动转账（ATS）扩展的模块化基础。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **模块化无障碍引擎与早期演进态**：核心引擎按事件类型解耦调度（窗口切换触发 WebView 覆盖注入、通知变更触发消息捕获），并预留了大量尚未实现的函数桩与详尽调试日志，表明首批观测到的 `Xenomorph` 仍处早期开发阶段但具备高度可扩展性。
* **标准化 REST 通信与动态加密**：借助合法开源库 `Retrofit2`（基于 OkHttp）与 `/ping`、`/metrics` 接口交互；注册阶段使用硬编码初始密钥校验，后续消息则采用动态变化的 AES 密钥、随机 IV 及 Base64 编码的 SHA-256 摘要保障传输机密性与完整性。
* **与 `Alien` / `Cerberus` 的强同源特征**：除复用同一无障碍诱导 HTML 资源页、相似日志字符串与类名外，其用于追踪运行状态的 `SharedPreferences` 配置文件直接命名为 `ring0.xml`，与原始 `Alien` 木马疑似开发者代号高度重合。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Xenomorph: a newly hatched banking Trojan - ThreatFabric](https://www.threatfabric.com/blogs/xenomorph-a-newly-hatched-banking-trojan)
