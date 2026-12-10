# [事件] 巴西WhatsApp定位诱饵WebView银行木马借冷启动葡语Toast直跳无障碍自授权窃密案

* **攻击类型**：密码框诱导（Credential Phishing） · 假 WhatsApp 实时定位器社工诱饵、冷启动零界面葡语 Toast 强跳无障碍、无障碍服务自动点击授权（`A11y.getNodeInfoes`）与防卸载拦截、悬浮窗 + 远端 WebView 银行覆盖层窃密
* **活跃时间与地区**：2018 年起在巴西葡语区活跃（同家族多包名自动化批量换包变体，原档案未披露具体总感染量与涉案金额）
* **涉事软件与样本**：
  * **伪装应用与桌面名**：`WLocalize - Ache Já!`（无障碍曾用引流文案 `WhatsRastreio`）、`WhatsLocal - Ache Já!`（无障碍服务曾用文案 `WhatsLocaliza - Ache Já!`）
  * **包名与代码空间**：`service.webview.strongwebview`（实样 `4a021903`）、`service.webview.kiszweb`（实样 `bf531cb8`）、联动兄弟二阶段包 `service.webview.webkisz`；共用核心代码空间 `desire.fenix.service.novoapp.packages.*`（含 `MainActivity`、`MainService`、`A11y`、`ToastWindow`）
  * **恶意家族**：`Banker_WhatsLocal`
  * **远端 WebView / C2 域名**：`hxxps://bitsolution[.]info/?odjasijdaosi`（`bitsolution[.]info`）
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`（全局通配监听，未限定 `packageNames`，`canRetrieveWindowContent=True`）、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`RECEIVE_SMS`（Manifest 声明 16 项权限，主调核心对外呈现 `PACKAGE_USAGE_STATS` 与 `SYSTEM_ALERT_WINDOW`）
  * **本地落盘实样哈希**：
    * 变体一（`service.webview.strongwebview` / `WLocalize - Ache Já!`）：SHA-256 `4a0219032dc6e0b99fcbd61c3199a7c3ad6734b497fe8e262da0f8377c4ba807`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Banker_WhatsLocal_4a0219032dc6e0b9.apk`）
    * 变体二（`service.webview.kiszweb` / `WhatsLocal - Ache Já!`）：SHA-256 `bf531cb83c6d1c374efe5df8d906a5a6f72cc94548eb6717320c2811e3d8e1e8`（样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Banker_WhatsLocal_bf531cb83c6d1c37.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工诱饵推广与批量换包投放

* **行为序列与强迫交互**：
  1. 攻击团伙利用用户对“免费实时追踪他人 WhatsApp 位置与号码”的好奇与偷窥心理，以 `WLocalize - Ache Já!` 与 `WhatsLocal - Ache Já!` 等名称投放恶意 APK。
  2. 两份实测样本 `4a021903` 与 `bf531cb8` 体积严格同为 `1,414,652` 字节，仅替换包名（`service.webview.strongwebview` / `service.webview.kiszweb`）与展示名称，完整复用相同的代码空间与远端域名，体现自动化换名批量铺货特征。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名诱饵】**
> * `"WLocalize - Ache Já!"`（WLocalize——立即定位！）
> * `"WhatsLocal - Ache Já!"`（WhatsLocal——立即定位！）

#### 阶段 2：冷启动零说明页直跳系统无障碍与葡语 Toast 催促

* **行为序列与强迫交互**：
  1. 受害者点击图标启动应用后，`MainActivity.onCreate` 跳过任何正常应用主界面与权限说明页，仅弹出一条葡语 Toast 提示要求启用无障碍服务，同时调用 `MainActivity.setAccessibilityPermissions` 直接跳转系统 `ACCESSIBILITY_SETTINGS` 页面。
  2. 若受害者拒绝授权或退出设置页，后台 `MainService.a11yperms` 立即持续检测并反复重跳系统无障碍设置页，形成死缠式强迫交互（真机拒权测试中，拒权后退回应用 `MainActivity` 加载远端页）。
  3. 在系统「无障碍服务详情页」中，恶意服务描述利用三连 `<br>` 换行排版出“完全免费、实时追踪任何号码 WhatsApp”的营销话术，以此弱化并掩盖系统高危接管警告。
* **真实诱骗原话 / 界面文案**：

> **【冷启动葡语 Toast 催促原文（变体 `4a021903`）】**
> * `"Para utilizar o WhatsRastreio habilite a acessibilidade para nosso aplicativo!"`（要使用 WhatsRastreio，请为我们的应用程序启用无障碍功能！）
>
> **【冷启动葡语 Toast 催促原文（变体 `bf531cb8`）】**
> * `"Para continuar habilite o app WhatsLocaliza - Ache Já!"`（要继续使用，请启用 WhatsLocaliza - Ache Já! 应用！）
>
> **【无障碍服务详情页营销描述原文（变体 `4a021903` 实拍可见）】**
> * `"Utilize o WLocalize - Ache Já! Para rastrear o whats de quem você quiser! * Localize qualquer número em tempo real * Totalmente Gratuito * O Melhor rastreador para o whats!"`（使用 WLocalize - Ache Já! 追踪您想追踪的任何人的 WhatsApp！* 实时定位任何号码 * 完全免费 * 最好用的 WhatsApp 追踪器！）
>
> **【无障碍服务详情页营销描述原文（变体 `bf531cb8` 实拍可见）】**
> * `"Utilize o WhatsLocal - Ache Já! Para rastrear o whats de quem você quiser! * Localize qualquer número em tempo real * Totalmente Gratuito * O Melhor rastreador para o whats!"`（使用 WhatsLocal - Ache Já! 追踪您想追踪的任何人的 WhatsApp！* 实时定位任何号码 * 完全免费 * 最好用的 WhatsApp 追踪器！）

![阶段 2 实景（本机实拍）：WLocalize（4a0219032dc6）真机进入系统无障碍列表与服务详情页，展示“Use WLocalize - Ache Já!”开关、葡语免费实时定位诱导描述及后续系统全控弹窗与 WebView 落地状态](../../../../assets/samples/android/4a0219032dc6_utg_storyboard.png)

![阶段 2 实景（本机实拍）：WhatsLocal（bf531cb83c6d）真机无障碍列表、服务详情页及系统全控权限弹窗完整 UTG 流转序列](../../../../assets/samples/android/bf531cb83c6d_utg_storyboard.png)

#### 阶段 3：无障碍自点授权、悬浮窗升权与防退防卸载压制

* **行为序列与强迫交互**：
  1. 当系统弹出无障碍完全控制高危确认弹窗（`Allow ... to have full control of your device?`）且用户授权（或由既得机制配合触发）后，`A11y.onServiceConnected` 激活全局无障碍监听。
  2. 恶意服务调用 `A11y.getNodeInfoes` 遍历系统控件树，自动点击确认弹窗中的允许按钮及悬浮窗授权开关，自动连发系统 `BACK` 键退出设置界面；当用户尝试进入系统设置撤销无障碍权限或卸载应用时，同样通过连发 `BACK` 键压制覆盖警告与卸载界面。
  3. 随后由 `ToastWindow.launchDrawOverlay` 二次索要并启用 `SYSTEM_ALERT_WINDOW` 悬浮窗权限，同时联动拉起兄弟二阶段包 `service.webview.webkisz`。
* **真实诱骗原话 / 界面文案**：

> **【真机实拍系统无障碍列表与全控确认界面原文（`4a0219032dc6` / `bf531cb83c6d`）】**
> * 列表条目：`"WLocalize - Ache Já! Off"` / `"WhatsLocal - Ache Já! Off"`
> * 系统全控弹窗：`"Allow WLocalize - Ache Já! to have full control of your device?"` / `"Allow WhatsLocal - Ache Já! to have full control of your device?"`（允许 WLocalize / WhatsLocal - Ache Já! 完全控制您的设备吗？）
> * 权限子项：`"View and control screen"`（查看和控制屏幕）、`"View and perform actions"`（查看和执行操作）

![阶段 3 实景（本机实拍）：WLocalize（4a0219032dc6）在系统 Accessibility 已下载应用列表中的实拍帧](../../../../assets/samples/android/4a0219032dc6_raw_frame.png)

![阶段 3 实景（本机实拍）：WhatsLocal（bf531cb83c6d）在系统 Accessibility 已下载应用列表中的实拍帧](../../../../assets/samples/android/bf531cb83c6d_raw_frame.png)

#### 阶段 4：远端 WebView 加载与银行覆盖层凭据窃取

* **行为序列与强迫交互**：
  1. 完成无障碍与悬浮窗权限收割后，应用借助 `PACKAGE_USAGE_STATS` 与全局无障碍事件监测前台窗口切换，当识别目标移动银行或支付 App 启动时，通过悬浮窗与 WebView 加载远端地址 `hxxps://bitsolution[.]info/?odjasijdaosi` 渲染全屏银行登录/卡密覆盖层。
  2. 在当前离线真机复现测试中，当用户点击 `Deny` 拒绝无障碍授权后，应用退回 `MainActivity` 并尝试加载 `https://bitsolution.info/?odjasijdaosi`，因远端域名已失效解析失败（`net::ERR_NAME_NOT_RESOLVED`）而显示系统默认网页不可用页面（`GRACEFUL_STAY_OR_DEGRADE`）。
  3. 在远端服务存活期间，攻击者借此结合 `RECEIVE_SMS` 权限收集受害者网银账户凭据、密码与短信验证码，完成资金盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露远端动态下发银行覆盖层 HTML 内的具体银行表单原文（实测阶段远端域名已解析失效，界面仅显示 `Webpage not available`）。

---

### 真实样本静态逆向与代码对抗特征

* **两份在野 APK 字节级对照（`4a021903` vs `bf531cb8`）**：
  * **同源同体积批量换包**：两个样本 APK 大小均精确为 `1,414,652` 字节；含 1 个未加壳 DEX（分别为 `2,088,700` 字节与 `2,088,752` 字节），均无商用加壳特征；
  * **包名与显示名**：`4a021903` 为 `service.webview.strongwebview`（`WLocalize - Ache Já!`），`bf531cb8` 为 `service.webview.kiszweb`（`WhatsLocal - Ache Já!`），并在代码中联动 `service.webview.webkisz`；
  * **无障碍配置属性**：`desire.fenix.service.novoapp.packages.A11y` 声明 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，未限定 `packageNames`（全局通配监听所有窗口事件）；
  * **核心代码符号锚点**：
    * `desire.fenix.service.novoapp.packages.MainActivity.onCreate` / `setAccessibilityPermissions`（冷启动无 UI 直接弹窗 Toast 并跳转 `ACCESSIBILITY_SETTINGS`）；
    * `desire.fenix.service.novoapp.packages.MainService.a11yperms`（拒权检测与持续重跳循环）；
    * `desire.fenix.service.novoapp.packages.A11y.onServiceConnected` / `getNodeInfoes`（节点遍历自动点击允许/悬浮窗开关及连发 `BACK` 防卸载）；
    * `desire.fenix.service.novoapp.packages.ToastWindow.launchDrawOverlay`（二次引导开启悬浮窗权限）。
  * **Manifest 高敏权限命中**：AndroidManifest 共声明 16 项权限，明确命中 `BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`RECEIVE_SMS`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原归档未附外部网页报道 URL（本档案依据既有事件档案及两份本地在野样本真机 UTG 与字节逆向结果整理）。
* **真实下载样本**：
  * **实样 1：`Banker_WhatsLocal`（`service.webview.strongwebview` / `WLocalize - Ache Já!`）**（来源池：`local_android_pool`）
    * 完整 SHA-256：`4a0219032dc6e0b99fcbd61c3199a7c3ad6734b497fe8e262da0f8377c4ba807`
    * 样本总库解包路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Banker_WhatsLocal_4a0219032dc6e0b9.apk`
    * 本地实验库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Banker__4a0219032d.apk`
  * **实样 2：`Banker_WhatsLocal`（`service.webview.kiszweb` / `WhatsLocal - Ache Já!`）**（来源池：`local_android_pool`）
    * 完整 SHA-256：`bf531cb83c6d1c374efe5df8d906a5a6f72cc94548eb6717320c2811e3d8e1e8`
    * 样本总库解包路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Banker_WhatsLocal_bf531cb83c6d1c37.apk`
    * 本地实验库路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Banker__bf531cb83c.apk`
