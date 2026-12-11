# [sample] Banker 假冒 WhatsApp 号码追踪器 WhatsWhere 诱开无障碍并自授权与拦截卸载样本剖析（1349c3c6）

* **攻击类型**：高危权限诱导（Android 无障碍服务滥用 + 虚假社交追踪诱饵 + 无障碍反向自点自授权 + 连按 BACK 反卸载锁死）
* **活跃时间与地区**：2018 年 · 巴西（葡萄牙语诱饵及银行木马活动，归属 `MalRadar_2014_2021` 样本池）
* **涉事软件与样本**：
  * **恶意家族**：`Banker`（归属母事件：`[事件] 巴西PixRevolution与PixBankBot与BrasDex即时支付劫持矩阵`）
  * **伪装应用与三名错配**：WhatsApp 实时号码定位追踪器；桌面显示名 `WhatsWhere - Ache Já!`，内部 Toast 提示中分别自称为 `WhatsRastreio` 与 `WhatsLocaliza`
  * **应用包名与无障碍服务**：`service.webview.webkisz`；系统无障碍服务名 `Serviço WhatsWhere - Ache Já!`（真机设置列表显示 `WhatsWhere - Ache Já!`）
  * **远端 WebView / C2 域名**：`https://bitsolution.info/?odjasijdaosi`（真机实测已失效，返回 `net::ERR_NAME_NOT_RESOLVED`）
  * **高危权限与敏感 API**：`AndroidManifest.xml` 共声明 16 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`PACKAGE_USAGE_STATS`、`RECEIVE_SMS`，并附带 `CAN_REQUEST_TOUCH_EXPLORATION_MODE`、`CAN_REQUEST_ENHANCED_WEB_ACCESSIBILITY` 等非常规无障碍能力标志；DEX 明文命中 `AccessibilityService` 与 `AccessibilityNodeInfo`
  * **样本哈希与体积**：SHA-256 `1349c3c6121a02cd6e7faf764feaae8326cc879f2f2e160a84c448a1c7dfbcc7`；APK 总计 `1,414,652` 字节（未加壳标准 APK，含 1 个明文 DEX 共 `2,088,724` 字节）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Banker_1349c3c6121a02cd.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：虚假“实时追踪任意 WhatsApp 号码”诱饵落地

* **行为序列与强迫交互**：
  1. 攻击者以“免费实时追踪任意 WhatsApp 账号位置/状态”的社工噱头诱导巴西用户安装恶意安装包 `service.webview.webkisz`。
  2. 样本存在显著的多重身份错配：桌面应用名显示为 `WhatsWhere - Ache Já!`，而程序运行期弹出的提示文案中却分别自称 `WhatsRastreio` 与 `WhatsLocaliza`，反映出黑产在多个马甲包间复用代码的拼装特征。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务详情页诱饵宣传文案（真机实采）】**
> * `"Utilize o WhatsWhere - Ache Já! Para rastrear o whats de quem você quiser!"`（使用 WhatsWhere - Ache Já! 追踪任何你想追踪的人的 WhatsApp！）
> * `"* Localize qualquer número em tempo real"`（* 实时定位任意号码）
> * `"* Totalmente Gratuito"`（* 完全免费）
> * `"* O Melhor rastreador para o whats!"`（* 最棒的 WhatsApp 追踪器！）

#### 阶段 2：冷启动双 Toast 闪现并无说明直跳系统无障碍设置

* **行为序列与强迫交互**：
  1. 应用冷启动进入 `onCreate` 时立即检测自身无障碍服务是否已开启。
  2. 若未开启，应用不展示任何前置说明页面或可取消选项，仅连续弹出两个自称 `WhatsRastreio` / `WhatsLocaliza` 的 Toast 提示，随即直接跳转至系统无障碍设置页（`ACTION_ACCESSIBILITY_SETTINGS`）。
  3. 在系统无障碍 `DOWNLOADED APPS` 列表中显示 `WhatsWhere - Ache Já! (Off)`，点击进入详情页可看到上述免费定位宣传文案；进一步点击开关将触发系统完全控制警告框（`Allow WhatsWhere - Ache Já! to have full control of your device?`）。
  4. 在真机动态测试中若点击 `Deny` 拒绝授权，应用回退至 `MainActivity` 加载的 WebView 页面尝试打开远端地址 `https://bitsolution.info/?odjasijdaosi`（当前该域名已不可解析，页面停留在 `Webpage not available` / `net::ERR_NAME_NOT_RESOLVED`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（冷启动双 Toast 引导）】**
> * 冷启动 `onCreate` 检测到未获无障碍权限后，无说明页且无取消按钮，直接连续弹出两个分别自称 `WhatsRastreio` 与 `WhatsLocaliza` 的 Toast 提示并强跳系统无障碍设置页。

![阶段 2 实景（本机实拍）：系统无障碍列表页 DOWNLOADED APPS 下显示伪装应用 "WhatsWhere - Ache Já! (Off)"](../../../../assets/samples/android/1349c3c6121a_raw_frame.png)

![阶段 2 实景（本机实拍 UTG 7 帧全链路流转图）：完整记录无障碍列表、WhatsWhere - Ache Já! 服务详情页葡语追踪宣传文案、系统完全控制警告弹窗点击 Deny，以及拒权后回落 MainActivity WebView 加载 https://bitsolution.info/?odjasijdaosi 解析失败页面](../../../../assets/samples/android/1349c3c6121a_utg_storyboard.png)

#### 阶段 3：获权后自动清理设置窗口并反向自点开关完成自授权

* **行为序列与强迫交互**：
  1. 一旦受害者开启 `Serviço WhatsWhere - Ache Já!` 无障碍服务，恶意组件立即取得全局界面事件与自动化点击控制权。
  2. 服务首先自动触发连续“最近任务”按键操作关闭系统设置页，抹除刚刚完成的授权现场。
  3. 紧接着，木马利用无障碍自动点击能力在系统悬浮窗及权限设置界面中**自主点击开关按钮**，自动完成 `SYSTEM_ALERT_WINDOW` 等后续高危权限的自授权闭环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段后台自点自授权时的附加界面文案。

#### 阶段 4：跨应用覆盖窃密与连按 BACK 强阻撤权卸载

* **行为序列与强迫交互**：
  1. 获权并完成悬浮窗自授权后，木马借助 `PACKAGE_USAGE_STATS` 监听前台银行应用启动，叠加覆盖层窃取银行账户凭据并配合 `RECEIVE_SMS` 拦截短信验证码。
  2. 当受害者发现异常并打开系统卸载器、卸载确认弹窗或返回无障碍设置试图撤权时，无障碍服务实时捕获窗口特征并**持续自动连按系统 `BACK` 返回键**，强行退回上一级或退出设置页面，彻底阻断用户卸载与撤销权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段反卸载拦截时的附加界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文结构**：经本地 ZIP/AXML/DEX 静态核验，本样本为未加壳标准 APK（总计 `1,414,652` 字节），含 1 个明文 DEX（`2,088,724` 字节），无商用加壳特征。
* **三名称错配与非常规无障碍声明**：
  * 同一样本对外混用三个产品名：`app_name` 为 `WhatsWhere - Ache Já!`，内部 Toast 分别使用 `WhatsRastreio` 与 `WhatsLocaliza`。
  * 清单除常规无障碍配置外，额外声明 `CAN_REQUEST_TOUCH_EXPLORATION_MODE`、`CAN_REQUEST_ENHANCED_WEB_ACCESSIBILITY`、`PACKAGE_USAGE_STATS`、`SYSTEM_ALERT_WINDOW`、`RECEIVE_SMS` 等共计 16 项权限，DEX 明文命中 `AccessibilityService` 与 `AccessibilityNodeInfo`。
* **自动自授权与反卸载对抗机制**：
  * 集成 `onCreate` 双 Toast 直跳无障碍设置、获权后连按最近任务关闭设置页、自动化自点悬浮窗权限开关以及监测卸载器界面连按 `BACK` 键拦截撤权的完整驻留对抗链。
* **远端 WebView 地址**：真机动态实测捕获 `MainActivity` 内嵌 WebView 目标地址为 `https://bitsolution.info/?odjasijdaosi`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页来源（本档案基于 `MalRadar_2014_2021` 样本池实测 APK 的静态取证与真机 UTG 动态分析生成；关联母事件见 `[事件] 巴西PixRevolution与PixBankBot与BrasDex即时支付劫持矩阵`）
* **真实下载样本**：
  * 完整 SHA-256：`1349c3c6121a02cd6e7faf764feaae8326cc879f2f2e160a84c448a1c7dfbcc7`
  * 样本总库归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Banker_1349c3c6121a02cd.apk`
  * 本地原始样本路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Banker__1349c3c612.apk`
  * 本地真机 UTG 实测目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Banker__1349c3c612`
