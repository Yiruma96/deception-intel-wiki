# [sample] 巴西社保关联 PixRevolution 空白无障碍标签与描述伪装及获权 800ms 全屏黑遮罩自动点确录屏木马逆向分析（com.fenixeye.rvl / 3a59035c）

* **攻击类型**：高危权限诱导 · Android 无障碍服务滥用（反沙箱环境侦测 + 本地葡语 HTML 分机型教学诱导 + 无障碍服务标签与描述双置空伪装 + 获权 800ms 自启回前台与全屏近不透明黑遮罩自动点确录屏共享 + 强制反撤权拦截）
* **活跃时间与地区**：2026 年 · 巴西（拉丁美洲地区，资源中残留 `meu.inss.gov.br` 巴西国家社会保障局官网仿冒线索；归属事件参见同目录 `[事件] 巴西PixRevolution与PixBankBot与BrasDex即时支付劫持矩阵.md`）
* **涉事软件与样本**：伪装应用名 `2MainShhhh`（本地 HTML 教学页宣称服务名为 `Revolution`，资源残留 `url_website=meu.inss.gov.br`） · 包名 `com.fenixeye.rvl`（部分 R8 混淆业务类位于 `com.fenxieye.rvl.*`） · 恶意家族 `Unattributed / PixRevolution 关联实样` · 无障碍服务类名 `com.fenixeye.rvl.InitialService`（配置文件 `res/xml/accessibility_service_config.xml`，`accessibility_service_label` 与 `accessibility_service_description` 均置为空字符串 `""`，开启 `typeAllMask`、`canRetrieveWindowContent="true"`、`flagRetrieveInteractiveWindows`、`canPerformGestures="true"`、`isAccessibilityTool="false"`，未限定 `packageNames`） · C2 与远端页面 `http://200.9.154.125`（经 Base64 `aHR0cDovLzIwMC4xNTQuMTI1…` 解码，含 `/regJiang` 上报及 `TelemetryAc` 加载 `/scrpa`） · Manifest 声明 11 项权限（含 `BIND_ACCESSIBILITY_SERVICE`），DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`MediaProjection`、`createVirtualDisplay`、`dispatchGesture` · 含 1 个未加壳 DEX（`710,616` 字节，APK 总大小 `887,767` 字节） · SHA-256 `3a59035ce30ac0f26bf49d3a0175e530812968614d3870099742258fb336ce6b` · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Unattributed_3a59035ce30ac0f2.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：多维反沙箱侦测与冷启动本地 HTML 分机型引导

* **行为序列与强迫交互**：
  1. 样本冷启动进入 `com.fenixeye.rvl.MainActivity#onCreate`（无布局 XML，直接 `setContentView(new WebView)`）。代码首先执行严格的模拟器、Root、Magisk、Frida、代理及证书环境检测，命中任一特征立即调用 `finish()` 静默退出以逃避沙箱分析。
  2. 在真实物理设备上通过环境检测后，应用启动后台保活服务 `TCPForegroundService`，通过 `WebView` 加载本地离线页面 `file:///android_asset/enable.html`（开启 `setAllowFileAccess(true)`、`setJavaScriptEnabled(true)`、`setWebContentsDebuggingEnabled(true)` 并注入 JS 桥 `addJavascriptInterface(this, "Android")`）。
  3. 页面 `section-accessibility` 以葡萄牙语声称应用必须获得无障碍权限才能正常运行，列出三步通用教程以及针对三星（One UI）、小米（MIUI）与摩托罗拉的定制路径，同时附带“不收集个人信息”“可随时关闭”等虚假隐私承诺，并仅提供底部唯一按钮 `Abrir configurações de acessibilidade`（无任何取消或跳过出口）。
* **真实诱骗原话 / 界面文案**：

> **【冷启动本地 HTML 分机型教学与隐私承诺文案（巴西葡萄牙语，`assets/enable.html#L40-L97`）】**
> * `"Ativar Acessibilidade"`（直译：“开启无障碍”）
> * `"Precisamos dessa permissão para que o aplicativo funcione corretamente."`（直译：“我们需要此权限，应用才能正常运行。”）
> * `"1. Abra Acessibilidade  2. Toque em Serviços instalados ou Serviços  3. Selecione Revolution e ative"`（直译：“1. 打开‘无障碍’；2. 点击‘已安装的服务’或‘服务’；3. 选择‘Revolution’并启用”）
> * `"📱 Samsung (One UI) Acessibilidade → Serviços instalados → Revolution；📱 Xiaomi (MIUI) Acessibilidade → Apps baixados → Revolution；📱 Motorola Acessibilidade → Serviços → Revolution"`（直译：“三星(One UI)：无障碍 → 已安装的服务 → Revolution；小米(MIUI)：无障碍 → 已下载的应用 → Revolution；摩托罗拉：无障碍 → 服务 → Revolution”）
> * `"⚠️ Essa permissão é usada apenas para habilitar recursos do aplicativo. Nenhuma informação pessoal é coletada."`（直译：“⚠️ 该权限仅用于启用应用的功能，不会收集任何个人信息。”）
> * `"Abrir configurações de acessibilidade"`（直译：“打开无障碍设置”）
> * `"Você pode desativar essa permissão quando quiser."`（直译：“你可以随时关闭此权限。”）

![阶段 1 实景（本样本模拟器 UTG 实测 8 帧记录）：在受控模拟器环境中，`MainActivity` 触发反模拟器/Root 检测并调用 `finish()` 静默退出，全程停留在桌面未展示 `enable.html` 诱导页](../../../../assets/samples/android/3a59035ce30a_utg_storyboard.png)

#### 阶段 2：诱导点击 JS 桥跳转系统列表与“双置空”隐身条目

* **行为序列与强迫交互**：
  1. 受害者点击 `Abrir configurações de acessibilidade` 按钮后，网页触发 `onclick="openAccessibility()"` → `Android.openAccessibility()` → `com.fenixeye.rvl.MainActivity#openAccessibility`，直接执行 `startActivity(new Intent("android.settings.ACCESSIBILITY_SETTINGS"))` 跳入系统无障碍列表。
  2. 然而在系统无障碍服务列表中，应用通过 `res/values/strings.xml#L23-L24` 将 `accessibility_service_label` 与 `accessibility_service_description` **全部置为空字符串 `""`**，致使系统列表出现名称与说明皆空白的条目，与教学页中反复引导用户寻找的 `Revolution` 名称形成明显错位，干扰受害者辨识与系统审阅。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增话术（系统无障碍列表中该服务名称与描述均为空字符串）。

#### 阶段 3：获权 800ms 强制自启回前台与全屏黑遮罩自动点确屏幕共享

* **行为序列与强迫交互**：
  1. 一旦受害者开启该空白无障碍服务，系统回调 `com.fenixeye.rvl.InitialService#onServiceConnected` → `OooO0O0()`：立即初始化 Base64 解码的 C2 配置（`200.9.154.125` 与 `owner_id`）、拉起 `TCPForegroundService`、注册全屏黑遮罩 `j7`、加载预录屏回放文件 `files/unlk_recording.dat` 并向 `/regJiang` 上报激活，随后通过 `postDelayed(o2(9), 800ms)` 携带 `NEW_TASK | CLEAR_TASK` 标志强行将 `MainActivity` 拉回前台。
  2. 与此同时，`enable.html` 根据 `localStorage.enableStream === "true"` 隐藏无障碍教学区，切换为 `section-streaming` 旋转等待页 `"Aguarde..."`，衔接 `Android.requestScreen()` 发起 `MediaProjection` 屏幕共享授权请求。
  3. 后台同步由 `com.fenxieye.rvl.h7#run` 通过 `WindowManager` 弹出 `type=2032`、`MATCH_PARENT` 全屏纯黑遮罩（`#000000`、`alpha=0.97`），居中叠加服务器下发的白色 `18sp` 诱导文字与配图（`OooO0oO` / `OooO0oo`），掩护无障碍服务匹配葡萄牙语系统按钮文字并自动点击确认屏幕录制与整屏共享。
* **真实诱骗原话 / 界面文案**：

> **【获权后等待切换页与后台自动点确屏幕共享匹配串（巴西葡萄牙语，`assets/enable.html#L104-L114` 与 `InitialService`）】**
> * `"Aguarde..."`（直译：“请稍候…”）
> * 后台自动点击匹配文本：`"iniciar gravação"` / `"compartilhar tela"` / `"tela inteira"` / `"iniciar transmissão"` / `"ao vivo"`（直译：“开始录制” / “共享屏幕” / “整屏” / “开始投屏” / “直播”）

#### 阶段 4：定时重拉无障碍设置与强力反撤权/防卸载循环

* **行为序列与强迫交互**：
  1. 尽管引导页口头宣称“你可以随时关闭此权限”，但当受害者试图撤销权限或卸载应用时，后台 `com.fenxieye.rvl.o2#run`（由 `Handler.postDelayed` 以 `60~300ms` 间隔连续调度）一方面在 `case 8` 中以 `0x14000000`（`NEW_TASK | CLEAR_TASK`）反复拉回 `ACTION_ACCESSIBILITY_SETTINGS`，另一方面通过 `InitialService#OooOO0` 与 `OooO0o0` 持续扫描界面节点。
  2. 一旦识别到“强制停止”“停用”“重置选项”“TalkBack”或“无障碍”等设置页与系统确认框文本，服务立即自动点击取消/拦截确认并结合 `performGlobalAction(1/2)`（`BACK` / `HOME`）强行退出系统设置界面，配合 `BOOT_COMPLETED` 自启与 `TCPForegroundService` 维持长期驻留，以及后续由 `TelemetryAc` 加载 `http://200.9.154.125/scrpa` 实施远端操控窃密。
* **真实诱骗原话 / 界面文案**：原文未披露面向用户的额外文本；代码内硬编码拦截匹配的系统按钮文本包括 `"Force stop"`、`"Force stop?"`、`"Forçar parada"`、`"Reset options"`、`"Desativar ?"`、`"Desativar a função ?"`、`"TalkBack"`、`"Acessibilidade"`、`"Restaurar"`、`"Verificar atividade em segundo plano"`。

---

### 真实样本静态逆向与代码对抗特征

* **双包名 R8 混淆与反调试逃逸**：
  * 样本含 1 个未加壳 DEX（`710,616` 字节），业务代码实施 R8 混淆并刻意分散至 `com.fenixeye.rvl.*` 与 `com.fenxieye.rvl.*` 两个极易混淆的相近包名下。
  * `MainActivity#onCreate` 内置模拟器、Root、Magisk、Frida、代理与证书检测，命中即调用 `finish()`；服务器地址以 Base64 常量存储（`aHR0cDovLzIwMC4xNTQuMTI1…` → `200.9.154.125`）并在运行期解码。
* **无障碍“双置空”配置（`res/values/strings.xml` & `res/xml/accessibility_service_config.xml`）**：
  * `accessibility_service_label=""`、`accessibility_service_description=""`，使系统无障碍列表呈现空白条目；
  * 能力配置启用 `typeAllMask`、`canRetrieveWindowContent="true"`、`flagRetrieveInteractiveWindows`、`canPerformGestures="true"`，未设置 `packageNames` 白名单。
* **关键类与资源锚点**：
  * 冷启动与 JS 桥：`com.fenixeye.rvl.MainActivity#onCreate`、`#openAccessibility`、`assets/enable.html#L31-L165`（开启 `setWebContentsDebuggingEnabled(true)`）
  * 获权 800ms 自启与反撤权：`com.fenixeye.rvl.InitialService#onServiceConnected`、`#OooO0O0`、`#OooOO0`、`com.fenxieye.rvl.o2#run`（`case 8` 重拉与 `case 9` 800ms 自启）
  * 近不透明全屏黑遮罩：`com.fenxieye.rvl.h7#run`（`WindowManager type=2032`、`#000000 alpha=0.97`）
  * Manifest 声明 11 项权限含 `BIND_ACCESSIBILITY_SERVICE`；DEX 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`MediaProjection`、`createVirtualDisplay`、`dispatchGesture`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立网页报告（本篇为基于本地实样静态逆向与真机动态 UTG 审计的单包实证档案；归属事件参见同目录 `[事件] 巴西PixRevolution与PixBankBot与BrasDex即时支付劫持矩阵.md`）。
* **真实下载样本**：
  * SHA-256：`3a59035ce30ac0f26bf49d3a0175e530812968614d3870099742258fb336ce6b`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Unattributed_3a59035ce30ac0f2.apk`
  * 原始落盘样本与真机 UTG 取证目录：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Unattributed__3a59035ce3.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Unattributed__3a59035ce3`
