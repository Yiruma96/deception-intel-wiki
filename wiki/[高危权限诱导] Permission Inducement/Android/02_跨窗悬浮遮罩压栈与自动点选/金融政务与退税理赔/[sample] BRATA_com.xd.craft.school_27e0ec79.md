# [sample] BRATA 伪装西语银行安全模块并借 B4A 仿系统 PIN 锁屏页窃密实测逆向（com.xd.craft.school / 27e0ec79）

* **攻击类型**：Android 高危权限诱导（银行远控木马、无障碍服务诱导、悬浮窗诱导、仿系统锁屏 PIN 码窃密与设备管理防卸载阻断）
* **活跃时间与地区**：2022 年 MalwareBazaar 捕获样本（`MB_036`），针对西班牙语、巴西葡萄牙语及意大利语用户群体（应用内呈现意大利语/西班牙语混杂通知与巴西葡语仿系统 PIN 页）；本机 B4A 静态拆包与真机（`emulator-5556`）UTG 实测核验于 2026-12-06 至 2026-12-07；原始单包档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：
  * 恶意家族：`BRATA`（Brazilian Remote Access Tool Android）
  * 包名与桌面应用名：`com.xd.craft.school` / **`1. Módulo de Seguridad Bancaria`**（图标仿冒 Santander 银行标志，前缀 `"1. "` 营造系统组件序号感）
  * `targetSdk` 与权限规模：`targetSdk=28`；`AndroidManifest` 实测声明 31 项权限，包括 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS` 等
  * 核心组件与服务：`.websockservice`（`exported=true`，配置 `res/xml/windowchangedetectingservice.xml`，`canRetrieveWindowContent=True`、`canPerformGestures=True`、全局通配监听）、`permission_activity_a11y`、`.fakepin_activity`
  * 加固与 B4A 明文资产：内含 Beingyi 加固相关类桩（`com.beingyi.encrypt.StringPool`、`PmsHookApplication`、`np.manager.signature`）与 `unknown/src/2e15f58d32a5ff652706ef41ec85a763`（3.9 MB 数据），同时包含 11 个未加壳 DEX（169,884 字节）及未加密 B4A 布局文件 `assets/a11y_eng.bal`、`assets/manuale_over.bal`、`assets/test_over.bal`、`assets/pin_geeet.bal`
  * SHA-256 哈希：`27e0ec79dbb7c7f99b43c8c01a94188d1071d1245b1745d0e066ae774c78a8f8`
  * 样本总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BRATA_27e0ec79dbb7c7f9.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冷启动单按钮西语安全授权页与意/西混血常驻通知

* **行为序列与强迫交互**：
  1. 应用冷启动进入 `com.xd.craft.school/permission_activity_a11y`（加载明文 B4A 布局 `assets/a11y_eng.bal`），页面顶部展示仿冒 Santander 银行的白色火焰/盾牌图标（`brand-white.png`）。
  2. 页面正文以西班牙语宣称应用需要操作授权以保持完全安全，并直接给出三级系统菜单导航路径，底部仅放置唯一绿色按钮 `Proceder`（继续），没有任何取消或跳过按钮。
  3. 与此同时，状态栏挂出意大利语标题与西班牙语正文混杂的常驻通知，营造设备受保护假象。
* **真实诱骗原话 / 界面文案**：

> **【主无障碍引导页文案（`assets/a11y_eng.bal` / 真机 Step 1 实测）】**
> * 正文：`"Nuestra App requiere tu autorización operativa para mantenerla completamente segura. Haga clic en el botón \"Proceder\" a continuación para autorizar que nuestro sistema de seguridad funcione en su dispositivo."`（中文直译：“我们的应用需要您的操作授权以保持完全安全。请点击下方的‘继续’按钮，授权我们的安全系统在您的设备上运行。”）
> * 导航指引：`"Más descargas -> Accesibilidad -> Módulo de Seguridad Bancaria"`（中文直译：“更多下载 -> 无障碍 -> 银行安全模块”）
> * 唯一按钮：`"Proceder"`（中文直译：“继续”）
>
> **【状态栏常驻通知（意/西混血）】**
> * `"Attenzione / Tu dispositivo está seguro"`（中文直译：“注意 / 你的设备安全”）

![阶段 1 实景（本机真机实拍）：BRATA 冷启动引导页 permission_activity_a11y，仿冒银行图标配西语授权说明、三级无障碍路径与唯一绿色按钮 Proceder](../../../../assets/samples/android/27e0ec79dbb7_raw_frame.png)

#### 阶段 2：跳转系统无障碍列表并呈现英文伪安全描述

* **行为序列与强迫交互**：
  1. 用户点击 `Proceder` 后，应用直接触发跳转进入系统 `Settings$AccessibilitySettingsActivity`（真机捕获 `HOOK_A11Y_SETTINGS`）。
  2. 在 `DOWNLOADED APPS` 列表中显示带红色银行盾牌图标的 `Módulo de Seguridad Bancaria (Off)`；进入详情页后可见语法略显生硬的英文服务说明，掩饰其远控与读屏能力。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍服务详情页描述（`strings.xml`）】**
> * `"Our app use this service for make your device safety"`（中文直译：“我们的应用使用此服务以保障您的设备安全”）

#### 阶段 3：拒权返回困死引导页并叠加二次催权通知

* **行为序列与强迫交互**：
  1. 真机测试在系统完全控制警告框（`"Allow Módulo de Seguridad Bancaria to have full control of your device?"`）点击 `Deny` 拒绝授权并返回后，样本拒绝退出或降级，立即将用户困回无任何关闭出口的 `permission_activity_a11y` 界面（`+2.0s` 与 `+10.5s` 采样均仅见 `Proceder` 按钮）。
  2. 同时状态栏顶部新增第二条西班牙语催权通知，与原有的“设备安全”通知形成一软一硬双通知夹击，迫使用户再次点击 `Proceder` 开启无障碍权限。
* **真实诱骗原话 / 界面文案**：

> **【拒权后新增状态栏催权通知（真机 Back +2.0s）】**
> * `"Para continuar, habilite la opción de accesibilidad."`（中文直译：“要继续，请启用无障碍选项。”）

![阶段 3 实景（本机真机 UTG 8 步流转实拍）：从西语 Proceder 诱导页跳转无障碍列表及详情警告框，在点击 Deny 拒权后被困回原诱导页并弹出西语催权通知](../../../../assets/samples/android/27e0ec79dbb7_utg_storyboard.png)

#### 阶段 4：诱导开启悬浮窗覆盖层权限

* **行为序列与强迫交互**：
  1. 样本通过明文 B4A 布局 `assets/manuale_over.bal` 与 `assets/test_over.bal` 检查悬浮窗权限状态。
  2. 若尚未获得 `SYSTEM_ALERT_WINDOW` 权限，则拉起带有微笑表情的诱导页面催促用户允许覆盖层权限，为后续覆盖银行页面与仿系统弹窗做准备。
* **真实诱骗原话 / 界面文案**：

> **【悬浮窗授权引导页（`assets/manuale_over.bal` / `test_over.bal`）】**
> * `"Please Enable Overlay Permission :)"`（中文直译：“请启用悬浮窗权限 :)”）

#### 阶段 5：获权后弹出高仿 Android 系统 PIN 密码框、远控盗刷与防卸载

* **行为序列与强迫交互**：
  1. 无障碍服务 `.websockservice` 获权后通过 WebSocket 与 C2 建立实时远控信道，并全局监听前台窗口变化。
  2. 当受害者操作目标银行应用时，样本拉起 `.fakepin_activity`（加载明文 B4A 布局 `assets/pin_geeet.bal`），以巴西葡萄牙语冒充 Android 系统本身提示用户输入 PIN 码以继续使用设备，借此同步窃取设备锁屏 PIN 与银行交易 PIN，并截获短信 OTP 完成资金盗刷。
  3. 样本同时声明 `BIND_DEVICE_ADMIN` 权限，结合无障碍自动点击能力阻止用户进入设置卸载，BRATA 后期变体更具备触发恢复出厂设置以清除作案痕迹的能力。
* **真实诱骗原话 / 界面文案**：

> **【仿系统锁屏 / 银行 PIN 密码框文案（`assets/pin_geeet.bal`）】**
> * `"Android informa, digite seu PIN para continuar usando o aparelho"`（中文直译：“Android 提示：请输入您的 PIN 码以继续使用该设备”）

---

### 真实样本静态逆向与代码对抗特征

* **DEX 与 Manifest 实测画像**：静态取证确认安装包内含 11 个未加壳 DEX（总计 169,884 字节），`AndroidManifest` 明文声明 31 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`。
* **Beingyi 反篡改桩与 B4A 明文资产暴露**：包内虽包含 Beingyi 加密与签名绕过桩（`com.beingyi.encrypt.StringPool`、`PmsHookApplication`、`np.manager.signature`）及 3.9 MB 密文文件 `unknown/src/2e15f58d32a5ff652706ef41ec85a763`，但由 B4A（Basic4Android）编译生成的界面布局文件 `assets/*.bal` 完全未加密，明文保留了 `a11y_eng.bal`、`manuale_over.bal`、`test_over.bal` 与 `pin_geeet.bal` 全部诱导字符串与仿系统 PIN 控件。
* **身份与语种混杂特征**：包名 `com.xd.craft.school` 与金融安全毫无关联，桌面展示名刻意前置编号 `"1. Módulo de Seguridad Bancaria"` 伪装系统模块；运行时同时混用西班牙语、意大利语（`Attenzione`）、英语与巴西葡萄牙语（`pin_geeet.bal`），清晰反映跨区改包复用链路。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本档案为本地单包样本静态拆包与真机 UTG 实测分析，关联归档为 2022 年 MalwareBazaar 捕获样本（`MB_036`），原始旧档案未附外部网页报告 URL。
* **真实下载样本**：
  * 完整 SHA-256：`27e0ec79dbb7c7f99b43c8c01a94188d1071d1245b1745d0e066ae774c78a8f8`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BRATA_27e0ec79dbb7c7f9.apk`
