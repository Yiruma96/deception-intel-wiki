# [事件] Xenomorph v3 全自动 RUM 引擎与窃取 Google Authenticator 2FA 银行木马

* **攻击类型**：高危权限诱导（无障碍服务滥用） · 自动化 MFA 绕过与移动银行木马
* **活跃时间与地区**：2023 年 1–3 月推出并披露 v3 版本，2023 年 8–9 月持续扩散欧美新战役 · 活跃覆盖西班牙（数周超 3,000 次下载）、美国（新增 30 余家美国银行，超 100 次下载）、葡萄牙（超 100 次下载）、意大利、比利时与加拿大，测试配置目标总数逾 400 家金融机构与加密货币钱包
* **涉事软件与样本**：恶意家族 `Xenomorph v3`（`Xenomorph.C`，由 `Hadoken Security Group` 运营）；主要伪装样本包括 Zombinder 捆绑体 `CoinCalc`（`com.samruston.flip`，`15e3c87290957590dbaf4522645e92933b8f0187007468045a5bd102c47ea0f4`）、伪装 `Play Protect` 载荷（`com.great.calm`，`9ce2ad40f3998860ca1ab21d97ea7346bf9d26ff867fc69c4d005c477c67a899`；`meritoriousness.mollah.presser`，`88d3cb485f405a6cec9d14e9ee2865491855897bfc9a958c0e7c06485a074d02`）以及 2023 年 8–9 月伪装 `Chrome` 更新的侧载样本（`com.peace.frequent`，`e2646afca109162f66b117ca8a7feed0272ab6d8822132dafd2d54d7553cbfde`；`com.mtnyrvojt.qtbxtwjnq`，`259e88f593a3df5cf14924eec084d904877953c4a78ed4a2bc9660a2eaabb20b`；`com.uhtvqsutg.igogiciut`，`257f041d1b6ed82808cd8ef07ec84cf141c38e5374b654de46879a3bc180c79c`）；关联 C2 与钓鱼/覆盖层服务器含 `vldeolan[.]com`、`cofi[.]hk`、`fobocontentplus[.]online`、`airlinesimulator[.]io`、`92l[.]info` 等；高危权限为无障碍服务、通知访问及默认短信应用角色。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Zombinder 捆绑与伪造浏览器升级页诱导侧载

* **行为序列与强迫交互**：
  1. 攻击者通过两条主路径投递恶意 APK：其一利用 `Zombinder` 将载荷与合法应用 `CoinCalc` 捆绑，运行后诱骗安装伪装为 `Play Protect` 的所谓“更新”；其二搭建钓鱼网页伪装 `Google Chrome` 浏览器更新，面向西班牙、美国与葡萄牙等地区批量诱导侧载。
  2. 同一分发服务器还同时承载面向桌面系统的伪装更新包（如 `BrowserUpdate.zip`），与 `RisePro`、`LummaC2` 等窃密木马并行投递。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（伪装 Play Protect 与 Chrome 升级诱饵）】**
> * 通过合法应用内弹窗或钓鱼落地页分别冒充 Google `Play Protect` 更新与 `Chrome` 浏览器升级，诱导受害者下载并侧载恶意安装包（权威报告未披露界面逐字文本）。

![阶段 1 实景（报告原图）：ThreatFabric 披露的 Hadoken Security Group 地下宣称与产品矩阵截图](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-e9dba0b38f_b52e099a.png)

#### 阶段 2：无障碍权限诱授与全自动提权防撤权

* **行为序列与强迫交互**：
  1. 安装启动后诱导受害者开启系统无障碍服务权限，一旦获权即激活 RUM 引擎内置的一系列系统设置操控模块（`grantPermissions`、`notificationAccess`、`defaultSmsApp-Role`、`disablePlayProtect` 等），自动检索并点击“允许”按钮完成自我提权。
  2. 针对小米 MIUI 与三星 One UI 等主流厂商定制系统，自动关闭 Doze 省电限制、拦截设置页告警，并启用防卸载、防撤回无障碍权限、防变更默认短信角色及防恢复出厂设置等持久化对抗模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：WebView 会话 Cookie 窃取与跨应用收割 Google Authenticator 2FA

* **行为序列与强迫交互**：
  1. 在受害者打开受监控的 400 余家银行或加密钱包（含 2023 年秋季新增的 30 余家美国主流银行与多款加密钱包）时，弹出动态解密的高仿登录覆盖层窃取账密等核心凭据。
  2. 当需要接管 Web 会话时，通过启用 JavaScript 接口的内置 WebView 呈现目标服务登录页，待受害者认证成功后立即提取含 `sessionid` 的完整会话 Cookie 回传 C2。
  3. 针对放弃短信验证码而改用验证器应用的金融机构，RUM 引擎触发 `getGoogle2FA` 条件模块：在后台自动拉起同设备上的 **Google Authenticator**，依托结构化匹配精准提取 2×3 位的 6 位动态 MFA 验证码并回传，同步辅以短信及通知拦截确保多因子认证全线失守。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：RUM 全自动 ATS 盗转与防休眠保活

* **行为序列与强迫交互**：
  1. 结合窃取的登录凭据、有效会话 Cookie 及实时捕获的 Google Authenticator 2FA 验证码，木马通过 `execute_rum` 调起 ATS 自动化转账脚本，全自动完成查余额、发起交易、填入 MFA 令牌与确认划款，全过程无需犯罪操作员手工介入。
  2. 配合 `antisleep` 常驻通知防止转账期间设备熄屏休眠，并借助 `clickOnPoint` 坐标点击与 `Mimic` 界面伪装能力提升复杂金融界面的操作成功率与隐蔽驻留时间。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的具体话术。

![阶段 4 实景（报告原图）：ThreatFabric 披露的 Hadoken 组织 Xenomorph 第三代（Xenomorph.C）RUM 无障碍运行时引擎地下广告截图](../../../../assets/report_screenshots/p1_perm/www-threatfabric-com-e9dba0b38f_ef564dca.png)

---

### 真实样本静态逆向与代码对抗特征

* **RUM 可编程无障碍运行时架构**：将无障碍操控抽象为远程可更新的 JSON 任务模块，集成触发条件判断、前置依赖校验、循环终止控制以及 UI 节点检索、文本抓取、按钮放行和全局导航等原子操作，使跨应用读取 Google Authenticator 界面与银行 App 自动转账可在统一框架下灵活编排。
* **WebView Cookie 拦截机制**：通过自定义 `WebViewClient` 监听目标认证页面加载完成回调，借助 Android `CookieManager` 检索关键会话标识（如 `sessionid`）并序列化外传，绕过常规凭据重放限制实现直接账户接管。
* **机型精细化持久化与反检测对抗**：内置面向三星与小米系统的专项防卸载、防撤权、防重置及省电白名单模块；同时结合 `antisleep` 保持设备唤醒、坐标级模拟点击补充复杂控件交互，并以 `Mimic` 合法页面伪装替代易暴露风险的图标隐藏手法。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ThreatFabric: Xenomorph v3 — A New Variant with ATS Targeting More Than 400 Institutions](https://www.threatfabric.com/blogs/xenomorph-v3-a-new-variant-with-ats-targeting-more-than-400-institutions)
  * [ThreatFabric: Xenomorph Malware Strikes Again — Over 30+ US Banks Now Targeted](https://www.threatfabric.com/blogs/xenomorph)
