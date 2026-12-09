# [事件] 2026五步强制系统保护向导借假TalkBack无障碍列表与Android14受限设置高亮教学诱权案

* **攻击类型**：高危权限诱导 · 劫持知名合法应用包名 + 五步不可跳过强制安全向导 + 伪造 `isAccessibilityTool="true"` + 高仿 TalkBack 系统无障碍列表与 Android 14 受限设置三点菜单（⋮）高亮教学诱导开启无障碍服务（`SegurancaProtecao_2026` 家族）
* **活跃时间与地区**：2026 年在野捕获（2026 年 12 月入库剖析） · 面向葡语区（巴西/葡萄牙）为主并内置 100+ 多语言资源目录（含 `values-pt`、`values-pt-rBR`、`values-pt-rPT`、`values-zh-rCN` 等）的全球 Android 终端 · 原文及本地采样池共见 2 枚已完整逆向与真机复现的独立变体实样
* **涉事软件与样本**：
  * **共同恶意引擎家族**：`SegurancaProtecao_2026`（核心代码命名空间 `com.seguranca.protecao.*`，无障碍服务 `com.seguranca.protecao.UiAssistBridge`，前台服务 `CommandControlService`，向导页 `SetupWizardActivity`，假无障碍列表页 `FakeAccessibilityActivity`，受限设置教学页 `RestrictedSettingsActivity`，悬浮引导服务 `GuidedOverlayService` / `OverlayService`，防卸载警告页 `AntiRemovalWarningActivity`）。
  * **高危权限与能力位**：Manifest 声明 28–35 项权限，共现 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`RECORD_AUDIO`、`CAMERA`、`CALL_PHONE`、`WRITE_SETTINGS`；无障碍配置同时开启 `canRetrieveWindowContent=True`、`canPerformGestures=True`、`canTakeScreenshot`、`flagRequestFilterKeyEvents` 及伪造 `isAccessibilityTool="true"`（全局通配监听，未限定 `packageNames`）。
  * **变体 1（劫持 ES 文件管理器包名）**：包名 `com.estrongs.android.pop`，桌面名与无障碍列表名 `Privacy`（界面宣称 `Sistema de Proteção` / `Otimizador de Bateria`），APK 大小 `2,719,756` 字节（单 DEX `2,836,420` 字节），SHA-256 `9ed7b9dc2436e88370cb8cdcd9a6bd33c0bf6f5271e4805e1c44ee97ab7bd3a3`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SegurancaProtecao_2026_9ed7b9dc2436e883.apk`。
  * **变体 2（劫持 MacroDroid 包名）**：包名 `com.arlosoft.macrodroid`，桌面名与无障碍列表名 `Rei dos Canais`（界面宣称 `Sistema de Proteção` / `Serviço de Proteção` / `Otimização de Bateria Avançada`），APK 大小 `3,392,558` 字节（单 DEX `3,463,796` 字节），SHA-256 `5be608a563a02c94dbf3b1812b3aa0685a6f8228b5dc74c773cc3c912adef7ba`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SegurancaProtecao_2026_5be608a563a02c94.apk`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：重打包劫持知名包名与冷启动索取电池优化白名单

* **行为序列与强迫交互**：
  1. 攻击者将 `com.seguranca.protecao.*` 恶意引擎直接重打包至知名合法工具包名下分发——**变体 1（`9ed7b9dc`）**盗用 ES 文件管理器包名 `com.estrongs.android.pop` 并把桌面名称改为中性隐私工具 `Privacy`；**变体 2（`5be608a5`）**盗用自动化工具包名 `com.arlosoft.macrodroid` 并把桌面名称改为流媒体诱饵 `Rei dos Canais`。
  2. 用户安装启动后，`MainActivity#onCreate()` 先拉起 `CommandControlService` 常驻前台服务（通知栏伪装为系统优化中），随即检查 `rat_prefs.setup_completed` 与无障碍开启状态，若未完成则立即关闭自身并强行导向不可跳过的全屏向导 `SetupWizardActivity`（`0 de 5` 进度条，无返回、无跳过按钮）。
  3. **变体 1 与变体 2 真机实测**均在冷启动第一时间叠加弹出系统「忽略电池优化 / 允许后台运行」授权框，同时底层向导页已渲染出“欢迎来到保护系统”及绿色主按钮 `AVANÇAR`。
* **真实诱骗原话 / 界面文案**：

> **【冷启动向导欢迎页与资源文本（`SetupWizardActivity` / `res/values/strings.xml`）】**
> * `"Bem-vindo ao Sistema de Proteção"`（直译：「欢迎使用保护系统」——真机向导 `0 de 5` 首屏标题）
> * `"Este assistente irá configurar a proteção do seu dispositivo em apenas alguns passos. Você precisará conceder algumas permissões para que a proteção funcione corretamente. Toque em AVANÇAR para continuar."`（直译：「本助手只需几步即可为您的设备配置保护。您需要授予一些权限以使保护正常工作。点击“前进”继续。」——向导首屏正文与按钮 `"AVANÇAR"`）
> * `"Bem-vindo ao Otimizador de Bateria"` / `"Seu dispositivo está otimizado para economizar energia"` / `"Ativar Otimização"`（直译：「欢迎使用电池优化器」/「您的设备已优化以节省电量」/「启用优化」——`9ed7b9dc` `strings.xml` 电池优化话术资源）

![阶段 1 实景（本机实拍）：变体 1（9ed7b9dc / Privacy）真机冷启动高清单帧，系统后台运行权限弹窗叠加在绿色锁标向导页“Bem-vindo ao Sistema de Proteção”与“AVANÇAR”按钮之上](../../../../assets/samples/android/9ed7b9dc2436_raw_frame.png)

![阶段 1 实景（本机实拍）：变体 2（5be608a5 / Rei dos Canais）真机冷启动高清单帧，请求“Allowing Rei dos Canais to always run in the background?”并覆盖在“Bem-vindo ao Sistema de Proteção”向导首屏之上](../../../../assets/samples/android/5be608a563a0_raw_frame.png)

#### 阶段 2：五步强制安全向导施压与链式索取高敏隐私权限

* **行为序列与强迫交互**：
  1. 用户点击向导唯一按钮 `AVANÇAR` 后进入第 1/5 步（`Etapa 1: Serviço de Proteção`），页面以绿色扳手图标与威胁列表宣称该保护服务用于“检测恶意应用、自动拦截威胁、实时保护数据”，下方仅提供唯一正向按钮 `ATIVAR SERVIÇO`。
  2. 在 `SetupWizardActivity#A()` 推进后续步骤（阶段 2–4）时，向导循环呈现 `"Configurando serviço de proteção..."`、`"Concedendo permissões necessárias..."`、`"Otimizando para proteção contínua..."`、`"Ativando proteção avançada..."` 等伪装配置进度提示，并按需/链式批量拉起 `requestPermissions` 索取录音、定位、短信、通讯录、相机、通话记录等高敏权限。
  3. 确认对话框文案以“启用优化/监控管理应用以保护设备或省电”为名要求用户继续，不提供降级或跳过分支。
* **真实诱骗原话 / 界面文案**：

> **【五步安全向导第 1–4 步核心恐吓与权限索取话术（`SetupWizardActivity` / `strings.xml`）】**
> * `"Etapa 1: Serviço de Proteção"` / `"O Serviço de Proteção precisa ser ativado para: • Detectar aplicativos maliciosos • Bloquear ameaças automaticamente • Proteger seus dados em tempo real"` / `"Toque em ATIVAR para habilitar o serviço."`（直译：「第 1 步：保护服务。保护服务需要启用以：• 检测恶意应用 • 自动拦截威胁 • 实时保护您的数据。点击“启用”以开启服务。」——按钮 `"ATIVAR SERVIÇO"`）
> * `"Configurando serviço de proteção..."` / `"Concedendo permissões necessárias..."` / `"Otimizando para proteção contínua..."` / `"Ativando proteção avançada..."`（直译：「正在配置保护服务……」/「正在授予必要权限……」/「正在优化以持续保护……」/「正在启用高级保护……」——向导伪进度状态文案）
> * `"Para funcionar corretamente, precisamos de: • Câmera - detectar ameaças visuais • Microfone - monitorar atividades suspeitas • SMS - verificar mensagens perigosas • Contatos - proteger sua lista • Localização - rastrear dispositivo roubado"`（直译：「为正常运行，我们需要：• 相机—检测视觉威胁 • 麦克风—监控可疑活动 • 短信—检查危险信息 • 通讯录—保护您的列表 • 定位—追踪被盗设备」——`5be608a5` 阶段 2 权限诱导清单）
> * `"Ao ativar este serviço, você permite que o Otimizador de Bateria monitore e gerencie apps para economizar energia. Deseja continuar?"`（直译：「启用此服务即表示您允许电池优化器监控和管理应用以节省电量。是否继续？」——`9ed7b9dc` `confirm_activation_message`）

#### 阶段 3：Android 14 受限设置三点菜单（⋮）逐字教学与高仿 TalkBack 假无障碍页

* **行为序列与强迫交互**：
  1. 针对 Android 13/14+ 对侧载应用开启无障碍设置的「受限设置（Restricted Settings）」拦截，该框架专门内置不可取消的弹窗逻辑（`SetupWizardActivity#D()` 与独立页面 `RestrictedSettingsActivity#h()`，`setCancelable(false)`）：逐字告知受害者点击 `"Abrir Configurações"` 跳转系统应用详情页（`ACTION_APPLICATION_DETAILS_SETTINGS`），点击右上角三点菜单 `(⋮)` 选择 `"Permitir configurações restritas"` 解锁受限设置后再返回。
  2. 此外，框架还内置高仿系统无障碍列表页面 `FakeAccessibilityActivity`（`android:label="Acessibilidade"`），将真实系统服务名 `TalkBack`、`Selecionar para ouvir`（选择朗读）、`Acesso por botão`（按键访问）与恶意条目 `Otimização de Bateria Avançada`（高级电池优化）混排展示，诱导用户把恶意开关等同于系统辅助功能。
  3. **跳转真实系统页与身份错位**：点击跳转按钮后，`SetupWizardActivity#w()` 拉起 `android.settings.ACCESSIBILITY_SETTINGS`，并在 API 34+（Android 14）中注入 `SETTINGS_EMBEDDED_DEEP_LINK_HIGHLIGHT_MENU_KEY="top_level_accessibility"` 与 `SETTINGS_EMBEDDED_DEEP_LINK_INTENT_URI` 直接高亮定位至本服务；同时 `GuidedOverlayService#d()` 在屏幕顶部 `y=100` 叠加 `#CC000000` 半透明悬浮指引条（10 秒后自动移除），指示用户寻找 `'Sistema de Proteção'`。而系统无障碍列表实际显示的却是桌面名 `Privacy`（变体 1）或 `Rei dos Canais`（变体 2），且服务说明统一写为看似正规的“企业界面渲染与无障碍优化服务”，配合配置文件伪造的 `isAccessibilityTool="true"` 规避部分隐私告警。
* **真实诱骗原话 / 界面文案**：

> **【Android 14 受限设置分步解锁教学文案（`SetupWizardActivity#D` / `RestrictedSettingsActivity#h`）】**
> * `"Configuração Especial Necessária"` / `"SIGA EXATAMENTE ESTES PASSOS: 1. Na próxima tela, clique em 'Otimização de Bateria Avançada' 2. Quando aparecer o aviso, clique em 'Allow restricted settings' (Permitir configurações restritas) 3. Depois ative o serviço normalmente 4. Volte para este app e aguarde a próxima etapa"`（直译：「需要特殊配置。严格按以下步骤操作：1. 在下一屏点击“高级电池优化”；2. 出现警告时点击“允许受限设置”；3. 然后正常启用服务；4. 回到本应用等待下一步」——按钮 `"Abrir Configurações"`）
> * `"Permitir configurações restritas"` / `"Para ativar o Assistente de Proteção você precisa liberar as configurações restritas do Android 14. Passos: 1. Toque em 'Abrir Configurações'. 2. No canto superior direito, toque no menu (⋮) e selecione 'Permitir configurações restritas'. 3. Confirme e volte para continuar a configuração."`（直译：「允许受限设置。为启用保护助手，您需要放开 Android 14 的受限设置。步骤：1. 点击“打开设置”；2. 在右上角点击菜单 (⋮) 并选择“允许受限设置”；3. 确认后返回继续配置。」）
> * `"不在允许的范围内：%1$s"`（`9ed7b9dc` `res/values-zh-rCN/strings.xml` 中文受限/拒绝提示）
>
> **【高仿 TalkBack 假无障碍列表、顶部悬浮遮罩与伪装服务描述（`FakeAccessibilityActivity` / `GuidedOverlayService` / `strings.xml`）】**
> * `"Acessibilidade"` / `"Serviços instalados"` / `"TalkBack"`（`"Feedback falado, auditivo e por vibração"`） / `"Selecionar para ouvir"` / `"Acesso por botão"` / `"Otimização de Bateria Avançada"`（`"Gerencia o consumo de energia do dispositivo"`）（直译：「无障碍 / 已安装的服务 / TalkBack / 选择朗读 / 按键访问 / 高级电池优化（管理设备能耗）」——高仿系统无障碍列表混淆条目）
> * `"👇 Encontre 'Sistema de Proteção' e toque para ativar"`（直译：「👇 找到“保护系统”并点击启用」——`GuidedOverlayService` 顶部悬浮指引文案）
> * `"Serviço de otimização de renderização e acessibilidade de interface corporativa."`（直译：「企业界面渲染与无障碍优化服务。」——系统无障碍列表 `android:description` / `summary`）

#### 阶段 4：拒权强滞留回环、防卸载恐吓与远控收割落地

* **行为序列与强迫交互**：
  1. **拒权回环与真机实测滞留**：跳入系统无障碍设置后，`SetupWizardActivity$b#run()` 每 `1000 ms` 轮询检查无障碍开启状态（最多 60 次），超时即以 `FLAG_ACTIVITY_REORDER_TO_FRONT` 强制重拉向导回前台；若用户在系统高风险完全控制弹窗（`"Allow Privacy to have full control of your device?"`）点击 `Deny` 并返回，`SetupWizardActivity#onResume()` 检测到未授权后立即回退进度并停留在 `"Configurando serviço de proteção... / Por favor, aguarde"` 滞留界面（真机 UTG 实测 +2.0s 与 +10.5s 均无法退出，形成 `TRAPPED_ON_LURE_SCREEN`）。
  2. **获权后远控接管与抗卸载**：一旦用户授予无障碍权限，向导显示 `"Parabéns! Seu dispositivo está agora protegido."` 随即把 `setup_completed` 置为 `true` 并跳转 `WebViewActivity` 或 `VisualScreenActivity` 加载远端页面。同时 `UiAssistBridge` 监听全局窗口内容、按键事件并支持手势注入与黑屏遮罩（`SET_BLACK_SCREEN_OPACITY`），配合 `CommandControlService` 分发 `GET_CONTACTS`、`SEND_SMS`、`REQUEST_HIERARCHY`、`EXEC_PLUGIN` 等远程控制指令；若用户尝试前往设置页停用或卸载，`UiAssistBridge` 监测 `accessibility_settings`、`uninstall_dialog`、`app_info`、`force_stop` 页面，并联动 `AntiRemovalWarningActivity` / `ScreenPersistenceActivity` 与 `AliveReceiver` / `BootReceiver` 实现锁屏顶起与重启复活。
* **真实诱骗原话 / 界面文案**：

> **【拒权滞留提示与获权完成欺骗文案（`SetupWizardActivity`）】**
> * `"Configurando serviço de proteção... / Por favor, aguarde"`（直译：「正在配置保护服务…… / 请稍候」——真机拒权返回后持续卡死的向导滞留页面文案）
> * `"✅ Configuração Concluída! / Parabéns! Seu dispositivo está agora protegido. O Sistema de Proteção está ativo e monitorando ameaças 24/7."`（直译：「✅ 配置完成！恭喜！您的设备现已受保护。保护系统已启用并 7×24 监控威胁。」——`5be608a5` 获权后诱导收尾提示）

![阶段 4 实景（本机实拍）：变体 1（9ed7b9dc / Privacy）真机全链路 10 帧 UTG 实录，依次展示电池优化弹窗、0 de 5 欢迎页、Etapa 1 启用服务页、系统无障碍列表中“Privacy / Serviço de otimização de renderização e acessibilidade de interface corporativa.”条目、系统完全控制警告弹窗点 Deny 后持续困在“Configurando serviço de proteção...”页面](../../../../assets/samples/android/9ed7b9dc2436_utg_storyboard.png)

![阶段 4 实景（本机实拍）：变体 2（5be608a5 / Rei dos Canais）真机全链路 10 帧 UTG 实录，展示后台运行请求、Bem-vindo ao Sistema de Proteção 欢迎页、Etapa 1 启用服务页、系统无障碍列表（含“Rei dos Canais / Off / Serviço de otimização de renderização e acessibilidade de interface corporativa.”条目）以及拒权返回后卡死在“Configurando serviço de proteção...”向导页](../../../../assets/samples/android/5be608a563a0_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 与多品牌包名劫持**：两枚实样均仅含 1 个未加壳 `classes.dex`（`9ed7b9dc` 为 `2,836,420` 字节、`5be608a5` 为 `3,463,796` 字节），外层盗用热门正当应用包名（`com.estrongs.android.pop` 与 `com.arlosoft.macrodroid`），内部却完全运行同源的 `com.seguranca.protecao.*` 代码框架。
* **伪造无障碍工具属性与权限滥用配置（`res/xml/accessibility_service_config.xml`）**：
  * 核心服务类均为 `com.seguranca.protecao.UiAssistBridge`，显式声明 `android:isAccessibilityTool="true"` 以图绕过 Android 13/14 受限设置与辅助功能限制，并同步声明 `canRetrieveWindowContent="true"`、`canPerformGestures="true"`、`canTakeScreenshot` 与 `flagRequestFilterKeyEvents`，未限定目标 `packageNames`（全局通配监听）。
* **多重高仿系统组件与持久化锚点**：
  * 高仿系统界面 Activity：`FakeAccessibilityActivity`（`android:label="Acessibilidade"`，`exported=true`）、`FakeServiceDetailActivity`（`android:label="Serviço de Proteção do Sistema"`）、`FakePermissionActivity`、`RestrictedSettingsActivity`（`excludeFromRecents=true`）。
  * 关键流转与对抗代码锚点：`MainActivity.onCreate` → `SetupWizardActivity.onCreate / G / L / C / A / D / w / y / onResume / p` → `SetupWizardActivity$b#run`（1000 ms 轮询）→ `RestrictedSettingsActivity#h / #g` → `GuidedOverlayService#d` → `CommandControlService#m0`（JSON 指令分发）与 `AntiRemovalWarningActivity` / `ScreenPersistenceActivity`；Manifest 另含 `MIUI.FORCE_PERSIST`、`OPPO/HUAWEI/SAMSUNG_PERSIST` 等厂商保活 `meta-data`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案基于本地在野实测样本静态逆向与真机 UTG 实测归档（暂无公开网页报告链接）。
* **真实下载样本**：
  * 本地样本 1 剖析报告：[SegurancaProtecao_estrongs_9ed7b9dc.md](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/samples/[sample]%20SegurancaProtecao_estrongs_9ed7b9dc.md)
    * 完整 SHA-256：`9ed7b9dc2436e88370cb8cdcd9a6bd33c0bf6f5271e4805e1c44ee97ab7bd3a3`
    * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SegurancaProtecao_2026_9ed7b9dc2436e883.apk`
  * 本地样本 2 剖析报告：[SegurancaProtecao_macrodroid_5be608a5.md](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[高危权限诱导]%20Permission%20Inducement/samples/[sample]%20SegurancaProtecao_macrodroid_5be608a5.md)
    * 完整 SHA-256：`5be608a563a02c94dbf3b1812b3aa0685a6f8228b5dc74c773cc3c912adef7ba`
    * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/SegurancaProtecao_2026_5be608a563a02c94.apk`
