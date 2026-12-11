# [sample] SegurancaProtecao 2026 劫持 ES 文件管理器包名与高仿 TalkBack 五步保护向导诱权分析（com.estrongs.android.pop / 9ed7b9dc）

* **攻击类型**：高危权限诱导 · Android 盗用知名工具包名、伪造无障碍工具标记与五步保护向导诱权
* **活跃时间与地区**：2026 年在野捕获 · 定向面向葡萄牙语（巴西）用户 · 单包实测样本
* **涉事软件与样本**：
  * 恶意家族：`SegurancaProtecao_2026`
  * 劫持包名与伪装桌面名：盗用 ES 文件管理器包名 `com.estrongs.android.pop`（非官方签名），桌面名伪装为中性隐私工具 `Privacy`
  * 无障碍服务：`com.seguranca.protecao.UiAssistBridge`（声明 `canRetrieveWindowContent=True`、`canPerformGestures=True`、伪造 `isAccessibilityTool=True`，全局通配监听）
  * 高危权限（Manifest 实测声明 28 项权限）：`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`CAMERA`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * 样本哈希与总库路径：SHA-256 `9ed7b9dc2436e88370cb8cdcd9a6bd33c0bf6f5271e4805e1c44ee97ab7bd3a3` · 本地样本总库 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SegurancaProtecao_2026_9ed7b9dc2436e883.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗用 ES 文件管理器包名与冷启动电池白名单诱导

* **行为序列与强迫交互**：
  1. 样本使用与同源变体 `5be608a5` 完全一致的 `com.seguranca.protecao.UiAssistBridge` 框架，换壳盗用知名应用 ES 文件管理器包名 `com.estrongs.android.pop`，桌面图标与名称伪装成中性工具 `"Privacy"`。
  2. 冷启动进入 `MainActivity` 后随即跳转至 `"Bem-vindo ao Sistema de Proteção"`（保护系统欢迎页，进度 `0 de 5`），顶部状态栏同时挂起伪装成系统优化服务的常驻通知。
  3. 欢迎页加载同时立即弹出系统电池优化白名单请求框（`RequestIgnoreBattery`），诱导用户点击 `Allow` 允许 `Privacy` 始终在后台运行。
* **真实诱骗原话 / 界面文案**：

> **【保护系统欢迎页、电池优化诱导与系统白名单弹窗（源码及真机实测画面）】**
> * `"Bem-vindo ao Sistema de Proteção"`（欢迎使用保护系统）
> * `"Bem-vindo ao Otimizador de Bateria / Seu dispositivo está otimizado para economizar energia / Ativar Otimização"`（欢迎使用电池优化器 / 您的设备已优化以节省电量 / 启用优化）
> * `"Let app always run in background? Allowing Privacy to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（允许应用始终在后台运行吗？允许 Privacy 始终在后台运行可能会缩短电池续航时间。您稍后可以在「设置 > 应用和通知」中更改此设置。）

![阶段 1 实景（本机实拍）：冷启动欢迎页「Bem-vindo ao Sistema de Proteção（0 de 5）」叠加系统电池优化白名单确认框](../../../../assets/samples/android/9ed7b9dc2436_raw_frame.png)

#### 阶段 2：五步强制保护向导与高仿 TalkBack 无障碍列表教学

* **行为序列与强迫交互**：
  1. 完成电池弹窗后停留在五步向导 `SetupWizardActivity` 第 `0 de 5` 页，绿色锁盾下方提示用户只需几步即可配置设备保护并需授予若干权限，底部提供唯一操作按钮 `"AVANÇAR"`（继续）。
  2. 点击继续后进入第 `1 de 5` 页 `"Etapa 1: Serviço de Proteção"`（第 1 步：保护服务），以绿色扳手图标搭配「检测恶意应用、自动拦截威胁、实时保护您的数据」三项安全防护说辞，要求用户点击 `"ATIVAR SERVIÇO"`（激活服务）。
  3. 向导内同时自绘包含 `TalkBack` 等系统条目的高仿无障碍设置页教学，并借助 Android 14 高亮深链引导直达系统无障碍设置中的 `Privacy` 条目。
* **真实诱骗原话 / 界面文案**：

> **【五步安全向导页面文案（真机实测画面）】**
> * `"Este assistente irá configurar a proteção do seu dispositivo em apenas alguns passos. Você precisará conceder algumas permissões para que a proteção funcione corretamente. Toque em AVANÇAR para continuar."`（此向导只需几步即可配置您设备的保护功能。您需要授予一些权限以使保护正常运行。点击「继续」以继续。）
> * `"Etapa 1: Serviço de Proteção — O Serviço de Proteção precisa ser ativado para: • Detectar aplicativos maliciosos • Bloquear ameaças automaticamente • Proteger seus dados em tempo real. Toque em ATIVAR SERVIÇO para habilitar o serviço."`（第 1 步：保护服务 — 需要激活保护服务以：检测恶意应用、自动拦截威胁、实时保护您的数据。点击「激活服务」以启用该服务。）

#### 阶段 3：伪造企业级无障碍服务描述、高危授权诱骗与拒权困死循环

* **行为序列与强迫交互**：
  1. 跳转系统 `Accessibility` 列表后，已下载服务栏显示 `Privacy`（状态 `Off`），其服务描述伪装为企业级界面渲染与无障碍优化服务，企图在名称与话术上同时合理解释高权限需求。
  2. 进入 `Privacy` 服务详情页开启 `Use Privacy` 时，系统弹出高风险控制权警告框（`View and control screen` 与 `View and perform actions`）。
  3. 真机 UTG 实测（7 节点 / 8 边）在系统警告框点击 `Deny` 拒绝授权并返回后，`SetupWizardActivity.onResume` 复查授权状态并立即将界面重置为正在配置等待页（`TRAPPED_ON_LURE_SCREEN`），+2.0s 与 +10.5s 后仍持续显示转圈动画与 `"Por favor, aguarde"`，导致用户无法正常跳过或退出向导。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务伪装描述、系统高危确认框与拒权困死提示（源码及真机实测画面）】**
> * `"Serviço de otimização de renderização e acessibilidade de interface corporativa."`（企业界面渲染与无障碍优化服务。）
> * `"Allow Privacy to have full control of your device? Full control is appropriate for apps that help you with accessibility needs, but not for most apps."`（允许 Privacy 完全控制您的设备吗？完全控制权限适用于协助无障碍需求的应用，而不适用于大多数应用。）
> * `"Configurando serviço de proteção... Por favor, aguarde"`（正在配置保护服务……请稍候）

![阶段 3 实景（本机实拍）：10 帧真机 UTG 完整流转，展示从电池优化弹窗、五步安全向导、系统无障碍列表、高危授权警告框到拒绝授权后困死在配置等待页的全过程](../../../../assets/samples/android/9ed7b9dc2436_utg_storyboard.png)

#### 阶段 4：全局屏幕内容窃取、手势劫持与多维隐私收割

* **行为序列与强迫交互**：
  1. 一旦用户迫于循环施压授予 `com.seguranca.protecao.UiAssistBridge` 无障碍权限，样本即可凭借全局通配的 `canRetrieveWindowContent=True` 与 `canPerformGestures=True` 能力读取任意前台屏幕内容并模拟点击操作。
  2. 结合 `AndroidManifest.xml` 声明的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CAMERA`、`RECORD_AUDIO`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW` 与 `BIND_DEVICE_ADMIN` 权限，实施短信与联系人窃取、界面覆盖、应用列表收集及设备管理器防卸载控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与清单配置**：未加壳标准 APK（包体 `2,719,756` 字节，内含 1 个未加壳 DEX 共 `2,836,420` 字节，无商用加壳特征）；`AndroidManifest.xml` 声明 28 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CAMERA`、`RECORD_AUDIO`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`。
* **核心组件与方法锚点**：`com.seguranca.protecao.MainActivity.onCreate`、`SetupWizardActivity.onCreate` / `onResume` / `w` / `A`、`com.seguranca.protecao.UiAssistBridge`。
* **核心对抗手法**：
  * **知名包名劫持**：以非官方签名盗用 ES 文件管理器包名 `com.estrongs.android.pop`，桌面图标名另行伪装为 `Privacy`。
  * **伪造无障碍工具属性**：在 `UiAssistBridge` 配置中同时声明 `canRetrieveWindowContent=True`、`canPerformGestures=True` 且伪造 `isAccessibilityTool=True` 属性（全局通配监听，未限定 `packageNames`），伪装为企业级无障碍服务。
  * **状态复查滞留循环**：`SetupWizardActivity.onResume` 每次回到前台即复检无障碍状态，未授权时持续阻断用户退出向导。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样单包逆向分析档案，未关联独立外部网页报告（归属事件可参阅本地维基 `[事件] 2026五步强制系统保护向导借假TalkBack无障碍列表与Android14受限设置高亮教学诱权案`）。
* **真实下载样本**：
  * 本地采集恶意 APK 样本（`SegurancaProtecao_2026`），完整 SHA-256：`9ed7b9dc2436e88370cb8cdcd9a6bd33c0bf6f5271e4805e1c44ee97ab7bd3a3`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SegurancaProtecao_2026_9ed7b9dc2436e883.apk`（历史本地落盘对照路径：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__9ed7b9dc24.apk`）
