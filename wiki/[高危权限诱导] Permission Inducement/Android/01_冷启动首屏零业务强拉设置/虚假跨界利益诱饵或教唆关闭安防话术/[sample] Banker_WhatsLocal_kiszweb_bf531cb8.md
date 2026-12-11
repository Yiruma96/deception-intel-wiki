# [sample] Banker 兄弟变体「WhatsLocal - Ache Já!」冷启动直跳无障碍与 ToastWindow 二次索要悬浮窗样本（service.webview.kiszweb / bf531cb8）

* **攻击类型**：密码框诱导 · 巴西移动银行覆盖层木马（Banker_WhatsLocal 家族自动化换包变体，冷启动零取消直跳无障碍 + 葡语定位话术诱骗 + 自动 `BACK` 退设置 + `ToastWindow.launchDrawOverlay` 二次索要悬浮窗加载远端钓鱼 WebView）
* **活跃时间与地区**：2018 年 · 巴西（面向巴西葡语用户的 WhatsApp 定位诱饵银行木马变体；档案整理于 2026-12-06，单包实样未披露具体发案数与涉案金额）
* **涉事软件与样本**：伪装应用名称 `WhatsLocal - Ache Já!`（提示文本中亦使用 `WhatsLocaliza - Ache Já!`）；包名 `service.webview.kiszweb`；恶意家族 `Banker_WhatsLocal`（与 `4a021903` 严格同体积 `1,414,652` 字节的批量换包变体）；无障碍服务类名 `desire.fenix.service.novoapp.packages.A11y`；远端 WebView 钓鱼地址 `hxxps://bitsolution[.]info/?odjasijdaosi`；高危权限 Manifest 共声明 16 项，核心声明 `PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`RECEIVE_SMS` 与 `BIND_ACCESSIBILITY_SERVICE`；SHA-256：`bf531cb83c6d1c374efe5df8d906a5a6f72cc94548eb6717320c2811e3d8e1e8`（体积 `1,414,652` 字节；本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Banker_WhatsLocal_bf531cb83c6d1c37.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：自动化换包分发与冷启动零取消直跳无障碍

* **行为序列与强迫交互**：
  1. 攻击团伙通过自动化换名流水线批量铺货，将外层包名更换为 `service.webview.kiszweb`、桌面显示名替换为 `WhatsLocal - Ache Já!`（体积与 `4a021903` 严格一致，均为 `1,414,652` 字节），内部完整复用 `desire.fenix.service.novoapp.packages.*` 与同一套钓鱼基础设施。
  2. 应用冷启动后不提供正常功能与取消入口，由 `MainActivity.setAccessibilityPermissions` 直接跳转系统无障碍设置，拒权则通过 `MainService.a11yperms` 循环拉起。
* **真实诱骗原话 / 界面文案**：

> **【冷启动葡语启用提示】**
> * `"Para continuar habilite o app WhatsLocaliza - Ache Já!"`（要继续使用，请启用 WhatsLocaliza - Ache Já! 应用！）

#### 阶段 2：无障碍服务详情页免费追踪话术诱骗

* **行为序列与强迫交互**：
  1. 受害者进入系统「Accessibility（无障碍）」列表并点击 `WhatsLocal - Ache Já!` 打开服务详情页。
  2. 服务说明栏展示葡语「免费实时追踪任何人的 WhatsApp」营销诱饵文案，诱使用户在系统高危警告弹窗（`Allow WhatsLocal - Ache Já! to have full control of your device?`）中点击允许。（真机 UTG 实测完整复现了该 4 节点 / 5 边轨迹，拒权结果为 `GRACEFUL_STAY_OR_DEGRADE`。）
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页诱骗描述】**
> * `"Utilize o WhatsLocal - Ache Já! Para rastrear o whats de quem você quiser! * Localize qualquer número em tempo real * Totalmente Gratuito"`（使用 WhatsLocal - Ache Já! 追踪任何你想追踪的人的 WhatsApp！* 实时定位任何号码 * 完全免费；实测详情页截图末行亦可见 `"* O Melhor rastreador para o whats!"` 即「* 最棒的 WhatsApp 追踪器！」）

![阶段 2 实景（本机实拍）：Banker 样本（bf531cb83c6d）真机高清单帧，展示系统「Accessibility」已下载应用列表中的「WhatsLocal - Ache Já!」（Off）条目](../../../../assets/samples/android/bf531cb83c6d_raw_frame.png)

![阶段 2 实景（本机实拍）：Banker 样本（bf531cb83c6d）真机 7 帧 UTG 轨迹，展示进入「WhatsLocal - Ache Já!」服务详情页、弹出「Allow WhatsLocal - Ache Já! to have full control of your device?」系统弹窗，以及拒权退回 MainActivity 加载 bitsolution.info 报错的完整流程](../../../../assets/samples/android/bf531cb83c6d_utg_storyboard.png)

#### 阶段 3：自动发 `BACK` 退设置与 `ToastWindow` 二次索要悬浮窗

* **行为序列与强迫交互**：
  1. 无障碍服务获权后，木马自动发送 `BACK` 按键事件退出系统设置界面。
  2. 随后调用 `ToastWindow.launchDrawOverlay` 二次索要 `SYSTEM_ALERT_WINDOW` 悬浮窗权限，以获得在目标银行 App 上方压栈覆盖渲染的能力。
* **真实诱骗原话 / 界面文案**：原文未披露 `ToastWindow.launchDrawOverlay` 阶段的独立弹窗文本。

#### 阶段 4：加载远端 `bitsolution.info` WebView 钓鱼与网银覆盖窃密

* **行为序列与强迫交互**：
  1. 应用载入与 `4a021903` 共享的远端 WebView 基础设施 `hxxps://bitsolution[.]info/?odjasijdaosi`（真机实测因域名已失效，WebView 返回 `Webpage not available` 及 `net::ERR_NAME_NOT_RESOLVED`）。
  2. 在线活跃期间，样本利用无障碍全局窗口事件监听与悬浮窗权限，在网银或金融应用切入前台时注入高仿 WebView 登录表单与二阶段银行卡核验页，窃取账号、口令、短信验证码及卡号凭据（以下内嵌同序列 WebView 覆盖层参照图）。
* **真实诱骗原话 / 界面文案**：原文未披露该变体活跃期针对具体银行页面的逐字覆盖层文案；实测失效回退页可见 `"Webpage not available / The webpage at https://bitsolution.info/?odjasijdaosi could not be loaded because: net::ERR_NAME_NOT_RESOLVED"`。

![阶段 4 实景（同序列真实机制参照）：WebView 登录覆盖层交互流转参照，展示全屏「Hey, Login Now」账号输入与「Forgot password?」表单形态（图源为同机制 Chameleon 实测序列）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列真实机制参照）：二阶段银行卡详情核验 WebView 覆盖层参照，展示「Enter card details」标题、卡组织标识、「Card number」输入框与蓝色「Continue」按钮的绑卡索密页](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **包结构与加壳情况**：未加壳标准 APK（与 `4a021903` 严格同体积 `1,414,652` 字节），包含 1 个明文可读 DEX（`2,088,752` 字节），无商用加壳特征；静态可见性为 `clear`。
* **权限与无障碍能力位**：AndroidManifest 共声明 16 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`RECEIVE_SMS`、`SYSTEM_ALERT_WINDOW`。无障碍配置 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围为全局通配（未限定 `packageNames`）。
* **核心代码锚点与变体特征**：
  * `desire.fenix.service.novoapp.packages.MainActivity.setAccessibilityPermissions`
  * `desire.fenix.service.novoapp.packages.MainService.a11yperms`
  * `desire.fenix.service.novoapp.packages.A11y`
  * `desire.fenix.service.novoapp.packages.ToastWindow.launchDrawOverlay`
  * **共享外联基础设施**：`hxxps://bitsolution[.]info/?odjasijdaosi`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部公开网页报告（本档案基于本地样本静态逆向与真机动态 UTG 实测构建；归属关联事件：[巴西 WhatsApp 定位诱饵 WebView 银行木马借冷启动葡语 Toast 直跳无障碍自授权窃密案](./%5B%E4%BA%8B%E4%BB%B6%5D%20%E5%B7%B4%E8%A5%BFWhatsApp%E5%AE%9A%E4%BD%8D%E8%AF%B1%E9%A5%B5WebView%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E5%80%9F%E5%86%B7%E5%90%AF%E5%8A%A8%E8%91%A1%E8%AF%ADToast%E7%9B%B4%E8%B7%B3%E6%97%A0%E9%9A%9C%E7%A2%8D%E8%87%AA%E6%8E%88%E6%9D%83%E7%AA%83%E5%AF%86%E6%A1%88.md)）
* **真实下载样本**：
  * 完整 SHA-256：`bf531cb83c6d1c374efe5df8d906a5a6f72cc94548eb6717320c2811e3d8e1e8`
  * 样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Banker_WhatsLocal_bf531cb83c6d1c37.apk`
  * 本地实测路径：[Banker__bf531cb83c.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Banker__bf531cb83c.apk) · 真机 UTG 目录：[Banker__bf531cb83c](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Banker__bf531cb83c)
