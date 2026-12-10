# [事件] BRATA银行木马假安全警报诱开无障碍盗刷后强制出厂重置

* **攻击类型**：金融银行木马（Banking Trojan）· 高危权限诱导（无障碍服务滥用、悬浮窗诱导、设备管理员防卸载、仿系统锁屏 PIN 窃密与强制恢复出厂设置清痕）
* **活跃时间与地区**：2021 年 9 月至 2022 年 7 月（公开威胁报告披露及在野实样捕获期） · 起源于巴西并扩展至拉美及欧洲（意大利、西班牙等）国际范围；Zimperium 2022 年上半年移动威胁综述引述调查指出 44% 的受访者认为移动设备是安全性最薄弱的端点（高于笔记本电脑的 31%）
* **涉事软件与样本**：
  * 恶意家族：`BRATA`（Brazilian Remote Access Tool Android）
  * 伪装应用 1：`Vivo Internet Gratis`（包名 `com.vivointernetgratis`，冒充巴西电信运营商 Vivo 免费上网福利应用；签名证书伪造 `O=Google Inc.`；SHA-256：`4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8`，原始文件名 `brata.apk`，体积 `1,108,590` bytes；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BRATA-VivoFreeNet-APK_4c57c5eae5a1_4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BRATA-VivoFreeNet-APK_4c57c5eae5a1bae1.apk`）
  * 伪装应用 2：`1. Módulo de Seguridad Bancaria`（包名 `com.xd.craft.school`，桌面显示名刻意添加 `"1. "` 编号前缀并采用仿 Santander 银行白色火焰盾牌标识；SHA-256：`27e0ec79dbb7c7f99b43c8c01a94188d1071d1245b1745d0e066ae774c78a8f8`；本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BRATA_27e0ec79dbb7c7f9.apk`）
  * 无障碍服务与高危权限：`com.vivointernetgratis.AccService`、`.websockservice`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS`、`MediaProjection`、`.fakepin_activity`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装银行安全模块或运营商免费福利诱骗侧载

* **行为序列与强迫交互**：
  1. 攻击者面向巴西本土及欧洲（意大利、西班牙）移动银行用户实施多语种本地化伪装投放：在早期巴西诱饵变体中，恶意 APK 冒充当地电信运营商免费流量应用 `Vivo Internet Gratis`（`com.vivointernetgratis`），在清单层仅声明极简的基础权限并伪造 `O=Google Inc.` 证书信息以降低用户与静态审查戒心。
  2. 在面向西语及意语区的银行安全变体中，攻击者将桌面应用名伪装为带系统序列号前缀的 `1. Módulo de Seguridad Bancaria`（实际包名为无关的 `com.xd.craft.school`），并在应用界面使用仿照 Santander 银行标志的白色火焰图标，将自身包装为「银行安全模块」或设备安全保障组件诱导安装。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装名称与系统安全借口】**
> * `"1. Módulo de Seguridad Bancaria"`（1. 银行安全模块）
> * `"Vivo Internet Gratis"`（Vivo 免费上网）
> * `"Our app use this service for make your device safety"`（我们的应用使用此服务以保障您的设备安全——系统无障碍服务描述文本）

#### 阶段 2：冷启动单按钮无障碍诱导与明文路径导航

* **行为序列与强迫交互**：
  1. 银行安全模块变体（`com.xd.craft.school`）冷启动后直接进入 `permission_activity_a11y`（加载明文 B4A 布局 `assets/a11y_eng.bal`），界面中央展示白色火焰标识与暗色山峰背景，仅提供唯一绿色正向按钮 `Proceder`，无任何取消、跳过或关闭控件。
  2. 页面正文以西班牙语宣称应用需要操作授权以维持完全安全，并直接写明 Android 系统设置三级菜单导航路径（`Más descargas -> Accesibilidad -> Módulo de Seguridad Bancaria`）；同时在通知栏常驻一条意大利语标题与西班牙语正文混杂的伪装通知，声称设备处于安全状态。
  3. 用户点击 `Proceder` 后，应用直接拉起系统无障碍设置列表 `Settings$AccessibilitySettingsActivity`，在 `DOWNLOADED APPS` 下展示 `Módulo de Seguridad Bancaria (Off)`，诱导用户点入详情页并开启「Use Módulo de Seguridad Bancaria」。
* **真实诱骗原话 / 界面文案**：

> **【西语单按钮无障碍引导页原话（`assets/a11y_eng.bal`）】**
> * `"Nuestra App requiere tu autorización operativa para mantenerla completamente segura. Haga clic en el botón \"Proceder\" a continuación para autorizar que nuestro sistema de seguridad funcione en su dispositivo."`（我们的应用需要您的操作授权以使其保持完全安全。请点击下方的「继续」按钮，授权我们的安全系统在您的设备上运行。）
> * `"Más descargas -> Accesibilidad -> Módulo de Seguridad Bancaria"`（更多下载 -> 无障碍 -> 银行安全模块）
> * 唯一操作按钮：`"Proceder"`（继续）
>
> **【意/西混血常驻通知栏文案】**
> * `"Attenzione / Tu dispositivo está seguro"`（注意 / 你的设备安全）

![阶段 2 实景（本机实拍）：BRATA 仿冒 Santander 银行安全模块西语单按钮无障碍诱导页（com.xd.craft.school）](../../../../assets/samples/android/27e0ec79dbb7_raw_frame.png)

#### 阶段 3：拒权死锁回环、双通知夹击与悬浮窗权限诱导

* **行为序列与强迫交互**：
  1. 在系统弹出的高危全控确认框（`Allow Módulo de Seguridad Bancaria to have full control of your device?`）中，若用户选择点击 `Deny` 拒绝授权并返回，应用立即将界面强制困回没有任何退出通道的 `permission_activity_a11y` 引导页，持续仅显示 `Proceder` 按钮。
  2. 拒权返回的同时，应用在通知栏新增第二条西班牙语催权通知，与原有常驻「设备安全」通知形成一软一硬双通知夹击，持续施压用户重新进入无障碍设置开启权限。
  3. 当检测到悬浮窗权限（`SYSTEM_ALERT_WINDOW`）尚未授予时，样本继续加载 `assets/manuale_over.bal` 与 `assets/test_over.bal` 引导页，诱导用户放行跨应用覆盖显示权限，同时在后台结合设备管理员权限（`BIND_DEVICE_ADMIN`）增强防卸载与锁屏控制能力。
* **真实诱骗原话 / 界面文案**：

> **【拒权后新增西语催权通知】**
> * `"Para continuar, habilite la opción de accesibilidad."`（要继续，请启用无障碍选项。）
>
> **【悬浮窗权限引导页（`assets/manuale_over.bal` / `assets/test_over.bal`）】**
> * `"Please Enable Overlay Permission :)"`（请启用悬浮窗权限 :)）

![阶段 3 实景（本机实拍）：BRATA 真机 8 步 UTG 流转（单按钮引导页→跳转无障碍列表→系统全控授权框→拒权后困回诱导页并弹出西语催权通知）](../../../../assets/samples/android/27e0ec79dbb7_utg_storyboard.png)

#### 阶段 4：仿系统 PIN 密码框窃密、黑屏虚拟显示盗刷与强制出厂重置毁迹

* **行为序列与强迫交互**：
  1. 取得无障碍与悬浮窗权限后，木马通过 `.websockservice` 监听前台窗口变化并与远控端实时通信；当受害者打开目标银行应用或处于敏感交互状态时，拉起高仿系统锁屏/认证页面 `.fakepin_activity`（加载 `assets/pin_geeet.bal`），以葡萄牙语冒充 Android 系统提示用户必须输入 PIN 码才能继续使用设备，从而同时窃取设备锁屏 PIN 与银行交易 PIN 码。
  2. 在具备录屏与虚拟显示能力的样本（如 `com.vivointernetgratis`）中，木马依托无障碍自动化能力自动点击同意 `MediaProjection` 录屏授权，并将屏幕亮度强制压零实现黑屏掩护，再通过 `virtual_display` 在后台隐藏虚拟显示屏上静默操作银行应用，同时利用短信权限截获 OTP 验证码完成资金盗刷。
  3. 依据 Zimperium 威胁研究报告披露，BRATA 在完成盗刷攻击后会触发设备恢复出厂设置（Factory Reset），将受害者手机上的所有数据与恶意活动痕迹彻底擦除，以阻断溯源取证。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Android 系统 PIN 密码窃密页（`assets/pin_geeet.bal`）】**
> * `"Android informa, digite seu PIN para continuar usando o aparelho"`（Android 提示：请输入您的 PIN 码以继续使用该设备）

---

### 真实样本静态逆向与代码对抗特征

* **Beingyi 商用加固与 B4A 明文布局资产混杂暴露**（`com.xd.craft.school`，`27e0ec79dbb7c7f99b43c8c01a94188d1071d1245b1745d0e066ae774c78a8f8`）：
  * 样本使用 Beingyi 加固壳对业务逻辑进行加密与反篡改保护，包含 `com.beingyi.encrypt.StringPool`、`PmsHookApplication`、`np.manager.signature` 签名校验桩以及约 `3.9 MB` 密文资源 `unknown/src/2e15f58d32a5ff652706ef41ec85a763`；APK 内含 11 个 DEX（合计 `169,884` 字节）及 31 项 Manifest 权限声明。
  * 尽管核心逻辑被加密保护，但应用基于 B4A（Basic4Android）开发，其资源目录下的界面布局文件 `assets/a11y_eng.bal`、`assets/manuale_over.bal`、`assets/test_over.bal` 与 `assets/pin_geeet.bal` 均保留明文字符串结构，直接暴露出无障碍引导文案、悬浮窗提示语以及 `.fakepin_activity` 仿系统 PIN 页文本。
  * 无障碍服务组件 `.websockservice`（`exported=true`）绑定配置文件 `res/xml/windowchangedetectingservice.xml`，开启 `canRetrieveWindowContent=True`、`canPerformGestures=True` 及全局窗口变化通配监听，配合 `BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`WRITE_SETTINGS` 实现控屏、短信截获与持久化驻留。
* **极简清单伪装与全栈后台控屏 API 集合**（`com.vivointernetgratis`，`4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8`）：
  * 未加壳标准 APK（体积 `1,108,590` bytes，含 1 个明文 DEX 共 `1,086,928` 字节），签名证书伪造 `O=Google Inc.`，Manifest 声明轻量基础权限并注册无障碍服务 `com.vivointernetgratis.AccService`（`BIND_ACCESSIBILITY_SERVICE`）。
  * DEX 字节层面明确包含 `AccessibilityNodeInfo`、`AccessibilityService`、窗口内容读取与全局手势/动作触发（`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`）、锁屏密钥校验（`keyguard_pin_check`）、屏幕录制（`MediaProjection`）、屏幕亮度归零黑屏遮罩（`WRITE_SETTINGS` / `screen_brightness_zero`）、虚拟显示创建（`createVirtualDisplay`）及 `webview_js_interface` 等关键高危接口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zimperium: Emerging Mobile Threats (BRATA)](https://zimperium.com/blog/half-year-review-emerging-mobile-threats-and-key-trends-in-2022)
* **真实下载样本**：
  * **样本 1（BRATA-VivoFreeNet-APK / `com.vivointernetgratis`）**：MalwareBazaar 归档标签 `live_malwarebazaar` · SHA-256 `4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/BRATA-VivoFreeNet-APK_4c57c5eae5a1_4c57c5eae5a1bae1a50beed28affdff722c89416886e5eda8088a06771cc29c8.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BRATA-VivoFreeNet-APK_4c57c5eae5a1bae1.apk`
  * **样本 2（BRATA / `com.xd.craft.school`）**：MalwareBazaar 归档样本 `MB_036` · SHA-256 `27e0ec79dbb7c7f99b43c8c01a94188d1071d1245b1745d0e066ae774c78a8f8` · 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/BRATA_27e0ec79dbb7c7f9.apk`
