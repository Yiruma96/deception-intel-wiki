# [sample] Banker 伪装「WLocalize - Ache Já!」冷启动葡语 Toast 直跳无障碍与双包联动窃密样本（service.webview.strongwebview / 4a021903）

* **攻击类型**：密码框诱导 · 巴西移动银行覆盖层木马（Banker_WhatsLocal 家族，极简高危权限 + 冷启动零界面葡语 Toast 直跳无障碍 + 营销式服务描述诱骗 + 获权自点确认、连发 `BACK` 防卸载与双包联动 WebView 钓鱼）
* **活跃时间与地区**：2018 年 · 巴西（面向巴西葡语用户的 WhatsApp 定位诱饵银行木马样本；档案整理于 2026-12-06，单包实样未披露具体发案数与涉案金额）
* **涉事软件与样本**：伪装应用名称 `WLocalize - Ache Já!`（引导 Toast 中亦沿用旧称 `WhatsRastreio`）；包名 `service.webview.strongwebview`；关联联动兄弟包 `service.webview.webkisz`；恶意家族 `Banker_WhatsLocal`；无障碍服务类名 `desire.fenix.service.novoapp.packages.A11y`；远端 WebView 钓鱼地址 `hxxps://bitsolution[.]info/?odjasijdaosi`；高危权限 Manifest 共声明 16 项，核心使用 `PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`RECEIVE_SMS` 与 `BIND_ACCESSIBILITY_SERVICE`；SHA-256：`4a0219032dc6e0b99fcbd61c3199a7c3ad6734b497fe8e262da0f8377c4ba807`（体积 `1,414,652` 字节；本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Banker_WhatsLocal_4a0219032dc6e0b9.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：WhatsApp 定位诱饵伪装与冷启动 Toast 强跳无障碍

* **行为序列与强迫交互**：
  1. 样本以「免费实时追踪任何人的 WhatsApp 账号」为卖点伪装成 `WLocalize - Ache Já!` 诱骗用户侧载安装；核心高危能力仅精简声明 `PACKAGE_USAGE_STATS` 与 `SYSTEM_ALERT_WINDOW`（Manifest 共 16 项权限，含 `RECEIVE_SMS`）。
  2. 冷启动时 `MainActivity.onCreate` 完全跳过应用主界面，仅弹出一条葡语 Toast 提示，便由 `setAccessibilityPermissions` 直接跳转系统 `ACCESSIBILITY_SETTINGS`。
  3. 若用户拒绝开启并退出设置页，`MainService.a11yperms` 立即触发反复重跳，持续将用户拉回无障碍列表。
* **真实诱骗原话 / 界面文案**：

> **【冷启动葡语 Toast 提示】**
> * `"Para utilizar o WhatsRastreio habilite a acessibilidade para nosso aplicativo!"`（要使用 WhatsRastreio，请为我们的应用启用无障碍权限！）

#### 阶段 2：营销化 `<br>` 分段无障碍服务描述诱骗全控授权

* **行为序列与强迫交互**：
  1. 受害者进入系统「Accessibility（无障碍）」已下载应用列表并点击 `WLocalize - Ache Já!` 进入服务详情页。
  2. 服务说明栏使用三连 `<br>` 换行排版的葡语广告文案，宣称可免费实时定位任何 WhatsApp 号码，掩盖全局通配窗口监听权限，诱导用户在随后的系统全控警告框（`Allow WLocalize - Ache Já! to have full control of your device?`）中点击 `Allow`。（真机 UTG 实测完整复现了该 4 节点 / 5 边轨迹，拒权结果为 `GRACEFUL_STAY_OR_DEGRADE`。）
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页诱骗描述】**
> * `"Utilize o WLocalize - Ache Já! Para rastrear o whats de quem você quiser! * Localize qualquer número em tempo real * Totalmente Gratuito"`（使用 WLocalize - Ache Já! 追踪任何你想追踪的人的 WhatsApp！* 实时定位任何号码 * 完全免费；实测详情页截图末行亦可见 `"* O Melhor rastreador para o whats!"` 即「* 最棒的 WhatsApp 追踪器！」）

![阶段 2 实景（本机实拍）：Banker 样本（4a0219032dc6）真机高清单帧，展示系统「Accessibility」已下载应用列表中的「WLocalize - Ache Já!」（Off）条目](../../../../assets/samples/android/4a0219032dc6_raw_frame.png)

![阶段 2 实景（本机实拍）：Banker 样本（4a0219032dc6）真机 7 帧 UTG 轨迹，展示无障碍列表、含葡语营销诱骗描述的「WLocalize - Ache Já!」服务详情页、「Allow WLocalize - Ache Já! to have full control of your device?」系统全控弹窗，以及拒权退回 MainActivity 后加载 bitsolution.info 报错的流转](../../../../assets/samples/android/4a0219032dc6_utg_storyboard.png)

#### 阶段 3：无障碍自点授权、连发 `BACK` 防卸载与双包联动

* **行为序列与强迫交互**：
  1. 获权后 `A11y.onServiceConnected` 与 `A11y.getNodeInfoes` 自动遍历屏幕控件节点，代为点击允许确认按钮与悬浮窗授权开关，无需受害者手动完成后续高危授权。
  2. 当弹出系统覆盖警告或受害者尝试进入应用管理/设置页卸载木马时，`A11y` 连续自动发送 `BACK` 按键事件强行压制警告与卸载界面。
  3. 同步联动拉起兄弟包 `service.webview.webkisz`，构建双包驻留与协同钓鱼链路。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外的弹窗文字；提权与防卸载操作均通过无障碍节点自动点击与 `BACK` 事件执行。

#### 阶段 4：加载远端 `bitsolution.info` WebView 钓鱼与网银覆盖窃密

* **行为序列与强迫交互**：
  1. 应用载入远端 WebView 钓鱼域 `hxxps://bitsolution[.]info/?odjasijdaosi`（真机实测时因该历史域名已失效，WebView 显示 `Webpage not available` 及 `net::ERR_NAME_NOT_RESOLVED`）。
  2. 在线活跃期间，该家族结合 `PACKAGE_USAGE_STATS` 前台进程探测与无障碍全局读窗能力，在目标移动网银或支付应用切入前台时通过 `SYSTEM_ALERT_WINDOW` 注入高仿 WebView 账密登录框与二阶段银行卡核验覆盖层，窃取登录口令、短信验证码及卡号信息（以下内嵌同序列 WebView 覆盖层参照图）。
* **真实诱骗原话 / 界面文案**：原文未披露活跃期针对具体银行页面的逐字覆盖层文案；实测失效回退页可见 `"Webpage not available / The webpage at https://bitsolution.info/?odjasijdaosi could not be loaded because: net::ERR_NAME_NOT_RESOLVED"`。

![阶段 4 实景（同序列真实机制参照）：WebView 登录覆盖层交互流转参照，展示全屏「Hey, Login Now」账号输入与「Forgot password?」表单形态（图源为同机制 Chameleon 实测序列）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列真实机制参照）：二阶段银行卡详情核验 WebView 覆盖层参照，展示「Enter card details」标题、卡组织标识、「Card number」输入框与蓝色「Continue」按钮的绑卡索密页](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **包结构与加壳情况**：未加壳标准 APK（`1,414,652` 字节），包含 1 个明文可读 DEX（`2,088,700` 字节），无商用加壳特征；静态可见性为 `clear`。
* **权限与无障碍能力位**：AndroidManifest 共声明 16 项权限，明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`PACKAGE_USAGE_STATS`、`RECEIVE_SMS`、`SYSTEM_ALERT_WINDOW`。无障碍配置 `canRetrieveWindowContent=True`、`canPerformGestures=False`、`isAccessibilityTool=False`，监听范围为全局通配（未限定 `packageNames`）。
* **核心代码锚点**：
  * `desire.fenix.service.novoapp.packages.MainActivity`：`onCreate`、`setAccessibilityPermissions`
  * `desire.fenix.service.novoapp.packages.MainService`：`a11yperms`（拒权循环拉起设置）
  * `desire.fenix.service.novoapp.packages.A11y`：`onServiceConnected`、`getNodeInfoes`（自动点击确认/悬浮窗开关与连发 `BACK` 防卸载）
  * **联动包与外联域**：兄弟包 `service.webview.webkisz`；远端 WebView `hxxps://bitsolution[.]info/?odjasijdaosi`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部公开网页报告（本档案基于本地样本静态逆向与真机动态 UTG 实测构建；归属关联事件：[巴西 WhatsApp 定位诱饵 WebView 银行木马借冷启动葡语 Toast 直跳无障碍自授权窃密案](../%E5%A8%B1%E4%B9%90%E5%BD%B1%E9%9F%B3%E4%B8%8E%E7%A0%B4%E8%A7%A3%E6%B8%B8%E6%88%8F/%5B%E4%BA%8B%E4%BB%B6%5D%20%E5%B7%B4%E8%A5%BFWhatsApp%E5%AE%9A%E4%BD%8D%E8%AF%B1%E9%A5%B5WebView%E9%93%B6%E8%A1%8C%E6%9C%A8%E9%A9%AC%E5%80%9F%E5%86%B7%E5%90%AF%E5%8A%A8%E8%91%A1%E8%AF%ADToast%E7%9B%B4%E8%B7%B3%E6%97%A0%E9%9A%9C%E7%A2%8D%E8%87%AA%E6%8E%88%E6%9D%83%E7%AA%83%E5%AF%86%E6%A1%88.md)）
* **真实下载样本**：
  * 完整 SHA-256：`4a0219032dc6e0b99fcbd61c3199a7c3ad6734b497fe8e262da0f8377c4ba807`
  * 样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Banker_WhatsLocal_4a0219032dc6e0b9.apk`
  * 本地实测路径：[Banker__4a0219032d.apk](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/android/%E6%A0%B7%E6%9C%AC%E5%BA%93/%E6%81%B6%E6%84%8F%E6%A0%B7%E6%9C%AC/Banker__4a0219032d.apk) · 真机 UTG 目录：[Banker__4a0219032d](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/%E8%B0%83%E7%A0%94%E7%BB%93%E6%9E%9C/01_%E5%AE%9E%E6%B5%8B%E5%BA%94%E7%94%A8%E5%88%86%E6%9E%90/%E6%81%B6%E6%84%8F%E5%BA%94%E7%94%A8/01_%E5%A4%8D%E7%8E%B0%E6%97%A0%E9%9A%9C%E7%A2%8D%E9%A1%B5%E9%9D%A2/Banker__4a0219032d)
