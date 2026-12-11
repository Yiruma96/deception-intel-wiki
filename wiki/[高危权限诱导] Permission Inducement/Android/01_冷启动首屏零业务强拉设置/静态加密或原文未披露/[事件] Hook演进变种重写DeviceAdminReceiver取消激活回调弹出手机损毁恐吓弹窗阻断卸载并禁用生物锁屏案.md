# [事件] Hook演进变种重写DeviceAdminReceiver取消激活回调弹出手机损毁恐吓弹窗阻断卸载并禁用生物锁屏案

* **攻击类型**：Android 银行木马（远控与覆盖层窃密） · 无障碍服务（Accessibility Service）诱导自动赋权 + 滥用 `DeviceAdminReceiver` 禁用生物锁屏与监听解锁 + 重写取消激活回调弹出设备损毁恐吓弹窗阻断卸载
* **活跃时间与地区**：2023 年 1 月 12 日由威胁行为者 `DukeEugene` 公开招租（月租 **7,000 美元**），2023 年 4 月 1 日发布更新，2023 年 4 月 17 日起开发者 `RedDragon` 以 **70,000 美元**兜售源码并在 4 月 19 日宣布停运、5 月 11 日宣称售出 · 全球金融与加密钱包用户；NCC Group 观测到的 23 台 `Hook` C2 服务器集中托管于俄罗斯，另有设施分布于荷兰、英国、美国、德国、法国、韩国与日本 · `Hook` 指令集由前代 `ERMAC` 的 30 条扩展至 58 条（v1）及 68 条（v2）
* **涉事软件与样本**：
  * **恶意家族与代码谱系**：`Hook`（v1 / v2，由 `ERMAC` 源码演进而来）
  * **分析样本包名与 SHA-256**：
    * `Hook`（`com.lojibiwawajinu.guna`）：`c5996e7a701f1154b48f962d01d457f9b7e95d9c3dd9bbd6a8e083865d563622`
    * `Hook`（`com.wawocizurovi.gadomi`）：`d651219c28eec876f8961dcd0a0e365df110f09b7ae72eccb9de8c84129e23cb`
    * `ERMAC`（`com.cazojowiruje.tutado`）：`e0bd84272ea93ea857cc74a745727085cf214eef0b5dcaf3a220d982c89cea84`
    * `ERMAC`（`com.jakedegivuwuwe.yewo`）：`6d8707da5cb71e23982bd29ac6a9f6069d6620f3bc7d1fd50b06e9897bc0ac50`
  * **攻击靶向应用与硬编码收款地址**：重点针对全球各类手机银行 App、Google 账号会话、Gmail、WhatsApp、Google Authenticator 及多款加密钱包（`Trust Wallet`、`Mycelium`、`Blockchain Wallet`、`Samourai`、`Bitcoin Wallet`、`Coinbase Wallet`、`MetaMask`，v2 新增 `Safepal` 与 `Exodus`）；内置剪贴板替换地址 BTC `bc1ql34xd8ynty3myfkwaf8jqeth0p4fxkxg673vlf`、ETH `0x3Cf7d4A8D30035Af83058371f0C6D4369B5024Ca`
  * **代表性 `Hook` C2 IP（已脱敏）**：`5.42.199[.]22`、`45.81.39[.]149`、`45.93.201[.]92`、`176.100.42[.]11`、`91.215.85[.]223`、`91.215.85[.]37`、`91.215.85[.]23`、`185.186.246[.]69`
  * **核心滥用权限与策略**：Android 无障碍服务（`AccessibilityService`）、`BIND_DEVICE_ADMIN`（`USES_POLICY_FORCE_LOCK`、`USES_POLICY_RESET_PASSWORD`、`USES_POLICY_DISABLE_KEYGUARD_FEATURES`、`USES_POLICY_WATCH_LOGIN`）、悬浮窗绘制权限、`MediaProjectionManager` 屏幕录制投屏、短信/通话/联系人/相机/定位与文件读写权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：首次启动引导开启无障碍服务与自动赋权

* **行为序列与强迫交互**：
  1. `Hook`（及 `ERMAC`）在受害设备上首次启动时，立即弹出引导窗口指示用户为该恶意应用启用 Android 无障碍服务（随后衔接系统原生无障碍风险确认提示框）。
  2. 一旦无障碍权限获批，木马即利用无障碍自动点击能力为自身授予悬浮窗覆盖（overlay）等高危权限，并在接收 C2 指令 `startadmin` 后引导或触发设备管理员（Device Admin）激活流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段诱导开启无障碍弹窗内的具体逐字文本（报告通过首次启动引导界面截图展示该交互步骤）。

#### 阶段 2：借 DeviceAdmin 禁用生物锁屏并配合无障碍监听明文密码

* **行为序列与强迫交互**：
  1. 最新版 `Hook`（v2）在声明 `BIND_DEVICE_ADMIN` 的策略文件 `@xml/buyanigetili` 中新增 `USES_POLICY_DISABLE_KEYGUARD_FEATURES` 与 `USES_POLICY_WATCH_LOGIN`，并扩展重写 `DeviceAdminReceiver` 回调方法。
  2. 当受害者在锁屏界面输错密码时，`onPasswordFailed()` 立即调用设备策略接口禁用锁屏指纹等生物识别功能，迫使受害者必须手动输入 PIN 或解锁密码；待其输入正确密码触发 `onPasswordSucceeded()` 后，木马再恢复锁屏功能以降低怀疑。
  3. 同步运行的无障碍服务在 `onAccessibilityEvent()` 中持续捕获窗口状态与文本变更事件实施键盘记录，从而截获受害者被迫手动输入的解锁凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立弹窗文本（锁屏降级与凭据捕获通过系统策略回调和后台无障碍监听完成）。

#### 阶段 3：目标应用监控、WebView 钓鱼覆盖层、实时投屏与加密资产窃取

* **行为序列与强迫交互**：
  1. 设备接入 C2 后上报已安装应用列表并拉取钓鱼注入清单；每当无障碍服务检测到目标银行或钱包 App 打开时，调用 `WebView.loadDataWithBaseURL()` 在前台覆盖高仿登录/验证界面窃取凭据，或利用 `addwaitview` / `addview` 全屏遮罩掩护后台操作。
  2. `Hook` 新增 `start_vnc`（借助 `MediaProjectionManager.createScreenCaptureIntent()`）串流受害者屏幕并配合点击、长按、滑动等无障碍手势指令实施远程交互控屏；同时支持自动点击 `Trust Wallet`、`Safepal`、`Exodus` 等钱包界面控件提取助记词、通过正则匹配 `TYPE_VIEW_TEXT_CHANGED` 劫持剪贴板中的 BTC/ETH 地址，以及利用 `WebViewClient.onPageFinished()` 窃取 Google 账号会话 Cookie。
* **真实诱骗原话 / 界面文案**：原文未披露下发至 `WebView` 的钓鱼覆盖层具体逐字 HTML 文案。

#### 阶段 4：重写 `onDisableRequested()` 触发手机损毁恐吓弹窗阻断卸载

* **行为序列与强迫交互**：
  1. 当受害者察觉手机异常并进入系统设置，试图取消恶意应用的「设备管理员」授权以进行卸载时，系统回调恶意扩展类中重写的 `onDisableRequested()` 方法。
  2. 该方法立即向系统停用确认对话框注入一条极端恐吓警告文本，暗示关闭管理员权限将导致手机彻底损毁，从而诱导受害者放弃取消授权并继续维持木马持久化驻留。
* **真实诱骗原话 / 界面文案**：

> **【重写 `DeviceAdminReceiver.onDisableRequested()` 触发的系统警告弹窗原话】**
> * `"Your mobile is die"`（你的手机已损毁 / 将报废 —— 在用户尝试撤销设备管理员权限时弹出以阻挠卸载）

---

### 真实样本静态逆向与代码对抗特征

* **`DeviceAdminReceiver` 权限与回调演化（高阶战术归类：防御规避、凭据访问）**：
  * 相较 `ERMAC` 仅重写 `onReceive()` 且包含 `WIPE_DATA` 策略，`Hook` v1 替换为 `RESET_PASSWORD`，而 `Hook` v2 进一步引入 `DISABLE_KEYGUARD_FEATURES` 与 `WATCH_LOGIN`（配置文件 `@xml/buyanigetili`），并完整重写 `onEnabled()`、`onDisabled()`、`onDisableRequested()`、`onPasswordFailed()` 与 `onPasswordSucceeded()` 五大回调，构建「锁屏降级逼密 + 卸载恐吓留存」双闭环。
* **无障碍键盘记录、覆盖层与助记词收割机制**：
  * **键盘记录与剪贴板劫持**：`onAccessibilityEvent()` 在 `Hook` 中重点监听 `TYPE_WINDOW_STATE_CHANGED`、`TYPE_WINDOW_CONTENT_CHANGED` 配合 `CONTENT_CHANGE_TYPE_TEXT` 提取输入内容（`ERMAC` 额外校验 `TYPE_VIEW_SELECTED`）；另基于 `TYPE_VIEW_TEXT_CHANGED` 匹配比特币/以太坊地址并替换为攻击者钱包。
  * **自动化钱包路径遍历**：识别钱包包名后按 UI 控件资源 ID（如 `com.wallet.crypto.trustapp:id/wallets_preference` 与 `item_wallet_info_action`）自动模拟点击导航至助记词页面提取文本并外传。
* **C2 协议融合与反逆向去冗余**：
  * `ERMAC` 采用 AES-256-CBC 加密 + Base64 编码的 HTTP POST（随机 `.php/` 路径）；`Hook` v1 引入基于 Socket.IO 的 WebSocket 双向通道；`Hook` v2 同时保留 WebSocket 与 `ERMAC` 式 HTTP 双协议栈（通过 `checkAP` 拉取指令）。
  * `ERMAC` 与 `Hook` v1 曾内置无实际业务作用的俄语干扰指令（意为 `"Die_he_who_reversed_this"`，创建并立即删除 `system.apk`），该冗余混淆代码在 `Hook` v2 中已被移除。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [From ERMAC to Hook: Investigating DeviceAdminReceiver Abuse and Keyguard Disabling in Android Malware - NCC Group](https://www.nccgroup.com/research/from-ermac-to-hook-investigating-the-technical-differences-between-two-android-malware-variants)
