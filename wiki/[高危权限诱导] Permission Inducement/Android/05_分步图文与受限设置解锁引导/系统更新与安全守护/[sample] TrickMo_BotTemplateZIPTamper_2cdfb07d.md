# [sample] TrickMo 假冒 Google services 并以 ZIP 伪加密及模板占位符对抗的银行木马样本分析（2cdfb07d）

* **攻击类型**：Android 移动银行木马与 WebView 凭据/锁屏 PIN 窃取（`Google services` 品牌冒用 · 本地多语言 HTML 分步引导开启无障碍 · ZIP 条目伪加密对抗静态解包 · 远端 `smartclickhub[.]eu` 接管）
* **活跃时间与地区**：2025 年捕获（MalwareBazaar 2022–2026 样本池 · 内置英文、法语、德语、西班牙语及波兰语多国界面文案）
* **涉事软件与样本**：
  * **伪装应用与宣称品牌**：桌面名与无障碍列表名均显示为 `Google services`，页面头部及教学文案交替使用 `Google services`、`Google Play services` 与 `Google Inc.`
  * **恶意家族**：`TrickMo`
  * **包名**：`breatham.li373.pai`
  * **关键组件**：无障碍服务 `breatham.li373.pai.A2wC`（`android:description` 为空）；多个随机命名 Activity（`StubActivity`、`EL_jyHnpCu`、`K8ahCdOuIed`、`Q06wlDFVTbTG`、`puFwYhltr`、`zdwdbOM1sCU`、`hY`、`VlGUhC`、`m2SPLg_UtP`）；Native 库 `libs/libipdetector.so`
  * **C2 与远端控制页**：`https://smartclickhub.eu/good/`
  * **高危权限**：`CALL_PHONE`、`CAMERA`、`PACKAGE_USAGE_STATS`、`PROCESS_OUTGOING_CALLS`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`REQUEST_INSTALL_PACKAGES`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`、`WRITE_SETTINGS`
  * **样本 SHA-256**：`2cdfb07d6cad4b2dcbbdb2713a99ae70dcdd2c049d2e3b356de4609a905e500a`（APK 体积 `6,700,324` 字节）
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TrickMo_2cdfb07d6cad4b2d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动伪装与多语言分步教学加载

* **行为序列与强迫交互**：
  1. 样本在桌面与系统应用列表中以 `Google services` 身份伪装存在；冷启动后由承载 `assets/www/index.html`（`239 KB`）的应用内 WebView Activity 接管前台。
  2. 页面 `DOMContentLoaded` 回调首先通过 JS 桥调用 `android.isAccessibilityServiceEnabled()` 检测无障碍服务是否已经启用；在未开启状态下隐藏加载指示器，立即调用 `android.startPushService()` 维持后台服务常驻，并渲染本地多语言三步引导区块（`foAccess` 与 `step_1`、`step_2`、`step_3`）。
  3. 引导文案根据系统语言自动切换（覆盖英语、法语、德语、西班牙语），并按终端厂商 ROM 特性动态调整第 2 步系统菜单名称（Xiaomi 设备提示 `Apps downloaded`，Samsung 设备提示 `Applications installed`），页面底部仅提供唯一绿色推进按钮 `#btn1`（`#689F39`），没有任何取消或跳过入口。
* **真实诱骗原话 / 界面文案**：

> **【本地 WebView 品牌伪装与英文三步引导文案（`assets/www/index.html#L13-L14, #L59-L65`）】**
> * `"Google services / Google Inc."`（Google 服务 / Google 公司——页面顶部伪装标识）
> * `"Activate Accessibility services for the correct application work."`（请开启无障碍服务，以保证应用正常运行。）
> * `"Step 1. - Go to Settings"`（第 1 步 - 进入设置）
> * `"Step 2. - Open \"Downloaded Services\""`（第 2 步 - 打开「已下载的服务」菜单；Xiaomi 分支为 `"Apps downloaded"`，Samsung 分支为 `"Applications installed"`）
> * `"Step 3. - Activate services for the Google services"`（第 3 步 - 为「Google services」开启服务）
> * `"Go to Settings"`（前往设置——页面底部唯一绿色按钮 `#btn1` 文案）
>
> **【同源法语 / 德语 / 西班牙语本地化引导文案（`assets/www/index.html#L28-L55`）】**
> * 法语：`"Activez les services d'accessibilité pour les travaux d'application corrects. / Étape 1. - Accédez aux paramètres / Étape 2. - Ouvrez le menu \"Services téléchargés\" / Étape 3. - Activer les services pour Google Play services / Aller aux paramètres"`（请开启无障碍服务以保证应用正确运行。/ 第 1 步 - 进入设置 / 第 2 步 - 打开「已下载的服务」菜单 / 第 3 步 - 为 Google Play services 开启服务 / 前往设置）
> * 德语：`"Aktivieren Sie Barrierefreiberdienste für die richtige Anwendungsarbeit. / Schritt 1. - Gehen Sie zu Einstellungen / Schritt 2. - Öffnen Sie das Menü \"Heruntergeladene Services\" / Schritt 3. - Aktivieren Sie die Dienste für den Google services / Gehe zu den Einstellungen"`（请开启无障碍服务以保证应用正确运行。/ 第 1 步 - 进入设置 / 第 2 步 - 打开「已下载的服务」菜单 / 第 3 步 - 为 Google services 开启服务 / 前往设置）
> * 西班牙语：`"Activar los servicios de accesibilidad para el correcto funcionamiento de la aplicación. / Paso 1. - Ve a Configuración / Paso 2. - Abra el menú \"Servicios descargados\" / Paso 3. - Activar servicios para Google services / Aceptar y continuar"`（开启无障碍服务以保证应用正常运行。/ 第 1 步 - 进入设置 / 第 2 步 - 打开「已下载的服务」菜单 / 第 3 步 - 为 Google services 开启服务 / 接受并继续）

#### 阶段 2：单按钮强跳系统无障碍与拒权锁定

* **行为序列与强迫交互**：
  1. 用户点击页面底部唯一按钮 `#btn1` 后，触发 `onclick="android.openAccessibilitySettings(true)"`，由原生 JS 桥直接拉起系统无障碍设置页。
  2. 在系统「已下载的服务」列表中，恶意无障碍服务 `breatham.li373.pai.A2wC` 的 `android:label` 显示为 `Google services`，而 `android:description` 为空，使受害者在授权页无法看到任何真实用途说明。
  3. 若用户未启用服务即按返回键或退出设置页，返回应用后仍停留在同一 WebView 引导页，页面既无「跳过」也无「不再提示」，且 `assets/www/inject.js` 调用 `android.setVar("ACB_Cancel","go")` 接管返回键行为，并继续通过 `android.startPushService()` 保持常驻等待用户再次点击跳转。
  4. 在自动化真机 UTG 沙箱遍历中，遍历器从桌面抽屉搜索 `"Google services"` 并静态跳转进入 `Q06wlDFVTbTG` → `ulgeg8Dkpo6tfk` → `zdwdbOM1sCU` 等混淆 Activity 时呈现空白界面且未触发权限页，表现出对非正常人工交互路径的运行期触发门限。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表项显示文本】**
> * `"Google services"`（仅展示服务名称，无任何 `android:description` 权限用途说明）

![阶段 2 实景（本机实拍）：TrickMo（2cdfb07d6cad）真机 8 帧 UTG 遍历序列，展示从桌面抽屉搜索 Google services 到静态切入空白混淆 Activity Q06wlDFVTbTG→ulgeg8Dkpo6tfk→zdwdbOM1sCU 的实测画面](../../../../assets/samples/android/2cdfb07d6cad_utg_storyboard.png)

#### 阶段 3：获权后跳转远端域并批量索取短信、电话与保活权限

* **行为序列与强迫交互**：
  1. 当无障碍服务启用后，用户再次回到应用或页面重载时，`DOMContentLoaded` 中 `android.isAccessibilityServiceEnabled()` 返回 `true`，随即执行 `window.location.href = "https://smartclickhub.eu/good/"` 跳转至远端控制页。
  2. `assets/www/inject.js` 检测到当前页面 URL 包含 `smartclickhub` 时，立即向系统批量申请 `READ_SMS`、`RECEIVE_SMS`、`READ_PHONE_STATE` 与外部存储权限，并在页面加载后第 5 秒与第 10 秒重复请求忽略电池优化（`requestIgnoreBatteryOptimizations`）以维持后台保活。
* **真实诱骗原话 / 界面文案**：原文未披露远端 `https://smartclickhub.eu/good/` 实时下发的界面话术（该页面内容于运行期远端加载，包内未静态包含）。

#### 阶段 4：标识符收集与凭据/卡密窃取覆盖层

* **行为序列与强迫交互**：
  1. 同一离线 HTML 模板（`assets/www/index.html#L385-L389`）中内置波兰语标识符采集覆盖层，引导受害者输入 6 至 16 位字符的账号标识符后点击 `Dalej` 提交。
  2. 结合无障碍全局通配监听能力与后续远端下发的网银/支付覆盖层及短信拦截通道，完成登录凭据、银行标识符与一次性验证码的同步收割。
* **真实诱骗原话 / 界面文案**：

> **【波兰语标识符收集覆盖层文案（`assets/www/index.html#L385-L389`）】**
> * `"Identyfikator powinno zawierać: od 6 do 16 znaków."`（标识符应包含 6 至 16 个字符。）
> * `"Dalej"`（下一步——提交按钮文案）

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 结构伪加密与伪目录混淆**：样本 DEX 未采用商用加壳，但刻意修改了 APK 的 ZIP 容器结构——共计 `56` 个条目（含 `assets/www/index.html`、`clicker.json`）在 ZIP 目录中被置为“加密”标志，且部分资源条目被挂载至 `classes.dex/`、`resources.arsc/` 伪目录下，导致常规标准解包器报错或漏读；绕过 ZIP 标志位直读压缩流后即可完整还原 `1,087,008` 字节 DEX 与全部 HTML/JS 资产。
* **HTML 构建器签名与占位符残留**：
  * `assets/www/index.html#L13-L14` 明文硬编码 `var app_title = 'Google services'`，并在未清理的开发注释中自曝模板名称为 `'bot template title (Android Update)'` 且保留 `%APP_TITLE%` 外部替换占位符。
* **关键代码与配置锚点**：
  * `assets/www/index.html#L59-L65, #L429`：分步教学文案及 `onclick="android.openAccessibilitySettings(true)"` 按钮绑定；
  * `assets/www/index.html#L471-L475`：`DOMContentLoaded` 中 `android.isAccessibilityServiceEnabled()` 判定与 `window.location.href = "https://smartclickhub.eu/good/"` 跳转；
  * `assets/www/inject.js#L2-L12`：`smartclickhub` 域判定下的权限批量申请、`android.setVar("ACB_Cancel","go")` 返回键接管及 `5s/10s` 定时保活请求；
  * `breatham.li373.pai.A2wC`：Manifest 声明的全局通配无障碍服务（`android:label="Google services"`，`android:description` 为空）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无独立公开网页分析报告（本档案基于本地样本二进制静态逆向与真机 UTG 实测构建，样本来源池：`MalwareBazaar_2022_2026`）。
* **真实下载样本**：
  * **SHA-256**：`2cdfb07d6cad4b2dcbbdb2713a99ae70dcdd2c049d2e3b356de4609a905e500a`
  * **样本总库归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/TrickMo_2cdfb07d6cad4b2d.apk`
  * **本地磁盘样本与 UTG 实测目录**：[TrickMo__2cdfb07d6c.apk](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/android/样本库/恶意样本/TrickMo__2cdfb07d6c.apk) · [TrickMo__2cdfb07d6c](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/TrickMo__2cdfb07d6c)
