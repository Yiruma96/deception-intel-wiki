# [事件] Android PixPirate双应用隐身图标与无障碍2FA拦截远控（IBM）

* **攻击类型**：高危权限诱导 · 无启动图标双应用架构、无障碍服务（Accessibility Service）滥用、设备端欺诈（ODF）与 2FA 短信劫持
* **活跃时间与地区**：2023 年 IBM Trusteer 披露分析（报告引用 Pix 平台于 2020 年 11 月上线，至 2023 年 3 月单月交易达 30 亿笔、交易额 1.25 万亿巴西雷亚尔 / 约 2500 亿美元，至 2023 年 5 月用户达 1.4 亿） · 巴西 · 集中针对集成 Pix 即时支付接口的巴西银行应用用户
* **涉事软件与样本**：恶意家族 `PixPirate`（由同一团伙自研的双组件架构：`Downloader` + `Droppee`）；伪装身份为“与银行关联的合法身份认证应用”；内嵌隐蔽载荷（内置模式下加密编码存放于下载器 `/assets/` 目录并伪装为 `.jpeg` 文件）；Droppee 导出服务 `com.companian.date.sepherd`（Intent-Filter 自定义 Action `"com.ticket.stage.Service"`）；核心欺诈函数 `strictPay_js.action.transfer`、`SendPageNode(1)`、`sendBalance()`（`inputPix()`、`continue2Password()`、`waitUntilPassword()`）；样本哈希：`Downloader SHA-256: 019a5c8c724e490df29020c1854c5b015413c9f39af640f7b34190fd4c989e81`、`Droppee SHA-256: 9360f2ee1db89f9bac13f8de427a7b89c24919361dcd004c40c95859c8ce6a79`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WhatsApp 与短信钓鱼诱导安装伪装下载器

* **行为序列与强迫交互**：
  1. 攻击者通过 WhatsApp 消息或短信钓鱼（Smishing）向目标发送恶意下载链接。
  2. 受害者被诱导下载并安装冒充银行关联认证工具的 PixPirate 下载器（Downloader）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼消息诱使受害者下载安装 Downloader，将其伪装为“与银行关联的合法身份认证应用（a legitimate authentication app associated with the bank）”。

#### 阶段 2：伪造“应用更新”释放无图标本体并诱导开启无障碍

* **行为序列与强迫交互**：
  1. 受害者启动 Downloader 后，界面提示安装“自身的更新版本”；用户确认更新后，Downloader 从 `/assets/` 提取伪装为 `.jpeg` 的加密载荷或直接从 C2 下载安装真正的 PixPirate 恶意本体（Droppee）。
  2. Droppee 在 Manifest 中故意不声明带 `android.intent.action.MAIN` 与 `android.intent.category.LAUNCHER` 的主活动，从而绕过 Android 10 及以上系统对 `SetComponentEnabledSetting` 隐藏图标的限制，使桌面完全无图标。
  3. Downloader 通过 `BindService`（使用 `BIND_AUTO_CREATE` 标志与 `ServiceConnection`）绑定并拉起 Droppee 的导出服务 `com.companian.date.sepherd`；Droppee 首次激活即弹窗引导受害者开启无障碍服务（Accessibility Service）权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Downloader 运行后向受害者请求“安装自身的更新版本（install an updated version of itself）”；Droppee 首次运行时弹窗提示用户允许其无障碍服务运行。

#### 阶段 3：无障碍自授权限、反检测侦察与脱离下载器持久化

* **行为序列与强迫交互**：
  1. 获得无障碍权限后，PixPirate 自动化为自身授予其余高危权限，并执行停用 Google Play Protect 及防卸载（anti-removal）操作，阻断用户清理。
  2. Droppee 注册多种系统事件接收器（Receivers），即使受害者后续手动卸载了 Downloader，Droppee 仍可在系统事件触发下长期独立驻留并重启。
  3. 恶意软件收集设备信息与已安装银行应用列表，执行反虚拟机/反模拟器（anti-VM/anti-emulator）及反调试检查，确认非分析环境后回传设备画像至 PixPirate C2。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窗口监控、自动化/远控 Pix 盗刷与 2FA 短信劫持

* **行为序列与强迫交互**：
  1. Droppee 持续监听无障碍事件 `TYPE_WINDOW_STATE_CHANGED` 获取前台窗口包名；一旦识别目标银行应用启动，即通过后台键盘记录窃取用户登录凭据、信用卡详情与账户信息并上传 C2。
  2. 实施自动设备端欺诈（ODF）时，恶意软件在屏幕上方弹出覆盖层遮蔽画面并禁用用户触控，随后在后台调起银行应用、调用 `strictPay_js.action.transfer`、`SendPageNode(1)` 及 `sendBalance()`（`inputPix()`、`continue2Password()`、`waitUntilPassword()`）自动跳转 Pix 转账页并填入欺诈收款信息与窃取的密码完成盗刷；或在受害者本人发起合法 Pix 转账时中途篡改收款账户与交易金额。
  3. 若因银行 UI 变动导致自动化脚本失效或遇高价值目标，攻击者可借助覆盖层屏蔽屏幕并通过 C2 切换为人工远程控制模式手动操作设备。
  4. 当银行流程要求双因素认证（2FA）时，PixPirate 读取、编辑并删除银行发来的 2FA 短信验证码，全程在受害者本机完成欺诈交易以规避银行风控检测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 1 实景（报告原图）：Cleafy 披露的 PixPirate 常见伪装银行认证应用名称与图标（Bonus Authenticator、Golden Star、Key Authenticator）](../../../../assets/report_screenshots/p1_perm/www-cleafy-com-27d862be4f_0e9a3fa1.png)

### 真实样本静态逆向与代码对抗特征

* **突破 Android 10+ 桌面隐藏限制的双应用架构**：传统银行木马依赖调用 `SetComponentEnabledSetting` 将 `MainActivity` 设为 `COMPONENT_ENABLED_STATE_DISABLED`，但在 Android 10 及以上版本中，非系统应用只要申请权限便无法再隐藏启动图标；PixPirate Droppee 通过彻底省略 `MAIN` / `LAUNCHER` 入口规避该限制，改由导出服务 `com.companian.date.sepherd`（Intent-Filter 自定义 Action `"com.ticket.stage.Service"`）供 Downloader 调用 `BindService`（`BIND_AUTO_CREATE` / `0x01`）配合 `ServiceConnection` 接口拉起与双向指令通信，并依靠系统事件接收器实现脱离 Downloader 后的持久化。
* **载荷隐匿与反分析能力**：内置释放模式下 Droppee 经加密编码伪装为 `.jpeg` 存放于 Downloader `/assets/` 目录；集成反调试、反虚拟机、重启自启、停用 Google Play Protect 与防卸载能力。
* **无障碍监听与 Pix 自动欺诈模块**：利用 `TYPE_WINDOW_STATE_CHANGED` 匹配目标银行包名，通过 `strictPay_js.action.transfer`、`SendPageNode(1)` 及 `sendBalance()` 子函数族（`inputPix()`、`continue2Password()`、`waitUntilPassword()`）结合覆盖层屏蔽与短信读写删接口执行全自动或人工远控设备端欺诈。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [IBM SecurityIntelligence — PixPirate: The Brazilian Financial Malware You Can't See (Part 1)](https://securityintelligence.com/posts/pixpirate-brazilian-financial-malware)
* [Cleafy Labs: PixPirate Brazilian Banking Trojan](https://www.cleafy.com/cleafy-labs/pixpirate-a-new-brazilian-banking-trojan)
* [IBM Think: PixPirate Brazilian Financial Malware](https://www.ibm.com/think/insights/pixpirate-brazilian-financial-malware)
