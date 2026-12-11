# [sample] SegurancaProtecao 2026 劫持 MacroDroid 包名与 Android 14 受限设置三点菜单教学诱权分析（com.arlosoft.macrodroid / 5be608a5）

* **攻击类型**：高危权限诱导 · Android 盗用知名包名、受限设置三点菜单教学、半透明指引遮罩与伪造无障碍工具标记
* **活跃时间与地区**：2026 年在野捕获 · 定向面向葡萄牙语（巴西）用户 · 单包实测样本
* **涉事软件与样本**：
  * 恶意家族：`SegurancaProtecao_2026`
  * 劫持包名与伪装桌面名：盗用自动化大厂包名 `com.arlosoft.macrodroid`（非 MacroDroid 官方签名），桌面名伪装为葡语流媒体诱饵 `Rei dos Canais`
  * 无障碍服务：`com.seguranca.protecao.UiAssistBridge`（声明 `canRetrieveWindowContent=True`、`canPerformGestures=True`、伪造 `isAccessibilityTool=True`，全局通配监听）
  * 辅助组件与资产：`SetupWizardActivity`、`RestrictedSettingsActivity`、`GuidedOverlayService`；包内嵌 9 份 HTML/JS 资产
  * 高危权限（Manifest 实测声明 35 项权限）：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CALL_PHONE`、`CAMERA`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * 样本哈希与总库路径：SHA-256 `5be608a563a02c94dbf3b1812b3aa0685a6f8228b5dc74c773cc3c912adef7ba` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SegurancaProtecao_2026_5be608a563a02c94.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：流媒体诱饵伪装、MacroDroid 包名劫持与电池白名单请求

* **行为序列与强迫交互**：
  1. 样本直接盗用知名自动化工具 MacroDroid 的官方包名 `com.arlosoft.macrodroid`，但在应用启动器中将名称伪装为葡萄牙语流媒体诱饵 `"Rei dos Canais"`，顶部状态栏同时以「系统服务 / 优化能耗」通知横幅持续伪装。
  2. 冷启动后率先请求忽略电池优化白名单（`RequestIgnoreBattery`），在 `"Bem-vindo ao Sistema de Proteção"`（`0 de 5`）绿色锁盾页之上弹出系统授权弹窗，要求允许 `Rei dos Canais` 始终在后台运行。
* **真实诱骗原话 / 界面文案**：

> **【保护系统欢迎页与电池白名单弹窗（真机实测画面）】**
> * `"Bem-vindo ao Sistema de Proteção"`（欢迎使用保护系统）
> * `"Let app always run in background? Allowing Rei dos Canais to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（允许应用始终在后台运行吗？允许 Rei dos Canais 始终在后台运行可能会缩短电池续航时间。您稍后可以在「设置 > 应用和通知」中更改此设置。）

![阶段 1 实景（本机实拍）：冷启动欢迎页「Bem-vindo ao Sistema de Proteção（0 de 5）」叠加 Rei dos Canais 后台运行电池白名单确认框](../../../../assets/samples/android/5be608a563a0_raw_frame.png)

#### 阶段 2：五步不可跳过安全向导与 Android 14 受限设置三点菜单教学

* **行为序列与强迫交互**：
  1. 应用随即把受害者锁入不可跳过的 5 步 `SetupWizardActivity` 防毒向导：第 `0 de 5` 页引导点击 `"AVANÇAR"`（继续）；第 `1 de 5` 页 `"Etapa 1: Serviço de Proteção"` 声称保护服务用于检测恶意应用、自动拦截威胁和实时保护数据，引导点击 `"ATIVAR SERVIÇO"`（激活服务）。
  2. 针对 Android 13/14 系统对侧载应用默认拦截无障碍开关的「受限设置（Restricted Settings）」防护机制，样本内嵌 `RestrictedSettingsActivity#h` 弹出分步拆盾教学，逐字指导用户点击「打开设置」后点按应用信息页右上角三点菜单（`⋮`）手动解除受限设置限制。
  3. 当跳转进入系统设置页时，`GuidedOverlayService#d` 会在设置页面顶部叠加半透明点击指引遮罩，并配合 1 秒定时轮询重拉机制防止用户中途退出。
* **真实诱骗原话 / 界面文案**：

> **【五步保护向导与 Android 14 受限设置三点菜单教学原文（源码及真机实测）】**
> * `"Este assistente irá configurar a proteção do seu dispositivo em apenas alguns passos. Você precisará conceder algumas permissões para que a proteção funcione corretamente. Toque em AVANÇAR para continuar."`（此向导只需几步即可配置您设备的保护功能。您需要授予一些权限以使保护正常运行。点击「继续」以继续。）
> * `"Etapa 1: Serviço de Proteção — O Serviço de Proteção precisa ser ativado para: • Detectar aplicativos maliciosos • Bloquear ameaças automaticamente • Proteger seus dados em tempo real. Toque em ATIVAR SERVIÇO para habilitar o serviço."`（第 1 步：保护服务 — 需要激活保护服务以：检测恶意应用、自动拦截威胁、实时保护您的数据。点击「激活服务」以启用该服务。）
> * `"Para ativar o Assistente de Proteção você precisa liberar as configurações restritas do Android 14. Passos: 1. Clique em 'Abrir Configurações'; 2. Toque no menu (⋮)..."`（要激活保护助手，您需要解除 Android 14 的受限设置。步骤：1. 点击「打开设置」；2. 点击菜单 (⋮)……）

#### 阶段 3：伪造企业无障碍服务说明与拒权困死循环

* **行为序列与强迫交互**：
  1. 进入系统 `Accessibility` 列表后，`Rei dos Canais` 显示为 `Off`，附带伪装描述 `"Serviço de otimização de renderização e acessibilidade de interface corporativa."`（企业界面渲染与无障碍优化服务），同测试机列表亦可见无描述的 `media player` 服务条目。
  2. 真机 UTG 实测（7 节点 / 8 边）在服务详情页触发高危权限确认框（真机测试序列点击 `media player` 条目触发 `"Allow media player to have full control of your device?"`），点击 `Deny` 拒绝并返回后，应用立刻卡死在第 1/5 步向导页，底部持续显示转圈动画与 `"Configurando serviço de proteção..."`（正在配置保护服务……请稍候），+2.0s 与 +10.5s 后仍无法退出引导页面（`TRAPPED_ON_LURE_SCREEN`）。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务伪装描述与拒权困死等待文案（源码及真机实测）】**
> * `"Serviço de otimização de renderização e acessibilidade de interface corporativa."`（企业界面渲染与无障碍优化服务。）
> * `"Configurando serviço de proteção... Por favor, aguarde"`（正在配置保护服务……请稍候）

![阶段 3 实景（本机实拍）：10 帧真机 UTG 完整流转，记录电池优化弹窗、五步安全向导、无障碍服务列表、系统高危控制确认框及拒权后困死在配置页的全过程](../../../../assets/samples/android/5be608a563a0_utg_storyboard.png)

#### 阶段 4：全局屏幕内容读取、手势劫持与多维隐私窃取

* **行为序列与强迫交互**：
  1. 一旦受害者按教学解除 Android 14 受限设置并启用 `com.seguranca.protecao.UiAssistBridge` 无障碍服务，样本即获得全局通配的 `canRetrieveWindowContent=True` 与 `canPerformGestures=True` 控制权。
  2. 结合 `AndroidManifest.xml` 声明的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`READ_CONTACTS`、`CAMERA`、`RECORD_AUDIO`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 与 `BIND_DEVICE_ADMIN` 权限，实施屏幕内容监控、短信窃取、自动化点击授权、悬浮窗覆盖及设备管理器防卸载控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与内嵌资产**：未加壳标准 APK（包体 `3,392,558` 字节，内含 1 个未加壳 DEX 共 `3,463,796` 字节，无商用加壳特征），包内包含 9 份 HTML/JS 资产。
* **清单权限声明**：`AndroidManifest.xml` 声明 35 项权限，命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE`、`CAMERA`、`RECORD_AUDIO`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。
* **核心组件与方法锚点**：`com.seguranca.protecao.SetupWizardActivity#D` / `#w` / `$b#run`、`RestrictedSettingsActivity#h`、`GuidedOverlayService#d`、`com.seguranca.protecao.UiAssistBridge`。
* **核心对抗手法**：
  * **包名劫持与诱饵分离**：使用非 MacroDroid 官方签名盗用 `com.arlosoft.macrodroid` 包名，桌面端却展示为葡语流媒体诱饵 `Rei dos Canais`。
  * **伪造无障碍工具标记**：`UiAssistBridge` 声明 `isAccessibilityTool="true"` 并开启全包通配监听，企图混入合法辅助工具白名单。
  * **顶部半透明引导遮罩与强拉**：`GuidedOverlayService#d` 在系统设置界面上层绘制半透明点击指引遮罩并配合 1 秒轮询重拉，引导受害者完成 Android 14 受限设置三点菜单（`⋮`）解封。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样单包逆向分析档案，未关联独立外部网页报告（归属事件可参阅本地维基 `[事件] 2026五步强制系统保护向导借假TalkBack无障碍列表与Android14受限设置高亮教学诱权案`）。
* **真实下载样本**：
  * 本地采集恶意 APK 样本（`SegurancaProtecao_2026`），完整 SHA-256：`5be608a563a02c94dbf3b1812b3aa0685a6f8228b5dc74c773cc3c912adef7ba`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SegurancaProtecao_2026_5be608a563a02c94.apk`（历史本地落盘对照路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__5be608a563.apk`）
