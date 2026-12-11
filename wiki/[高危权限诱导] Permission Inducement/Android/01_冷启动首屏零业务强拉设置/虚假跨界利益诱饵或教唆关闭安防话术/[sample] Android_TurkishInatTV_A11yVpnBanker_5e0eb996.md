# [sample] Android 土耳其仿冒 İnat TV 影视应用无障碍与 VPN 银行木马样本（5e0eb996：泄露 AOSP 密钥与设备管理员锁机）

* **攻击类型**：Android 银行覆盖层木马与无障碍手势劫持窃密（`Turkish-A11yVpnBanker` 家族 · 伪装土耳其热门影视/球赛应用 `İnat TV` 诱导开启全能无障碍服务 + 本地 `VpnService` 拦截通信 + 设备管理员锁机防卸载 + 网银覆盖盗转）
* **活跃时间与地区**：2025–2026 年捕获 · 主要针对土耳其地区移动网银与支付用户（应用引导界面采用土耳其语，借助当地热门免费影视应用绕过官方商店侧载分发；本档案为单体在野 APK 静态与真机实测实样，未披露该单包独立感染量与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与桌面名：`İnat TV`（界面内同时自称 `İnatbox` / `İnatBox` 并使用 `İnatv.2 *** BOX` 电视卡通图标）
  * 包名与基础信息：`spiritual.validity.catering`（`targetSdkVersion` 29，体积 `3,952,999` 字节；未加壳单 `classes.dex` 体积 `3,506,976` 字节）
  * 恶意家族：`Turkish-A11yVpnBanker`
  * 签名证书主体：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android`（公开泄露的 AOSP 测试签名密钥）
  * 高危权限与组件能力：`AndroidManifest.xml` 实测声明 32 项 `android.permission.*`（按 `<uses-permission>` 口径计 31 项），同时注册 `AccessibilityService`、`VpnService` 与 `DeviceAdminReceiver`（包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_VPN_SERVICE`、`BIND_INPUT_METHOD`、`CALL_PHONE`、`CAMERA`、`DISABLE_KEYGUARD`、`READ_CALL_LOG`、`READ_CONTACTS`、`READ_SMS`、`READ_PHONE_STATE`、`RECORD_AUDIO`、`REQUEST_DELETE_PACKAGES`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`RECEIVE_BOOT_COMPLETED` 等）；DEX 明文命中 `AccessibilityService`、`AccessibilityNodeInfo`、`MediaProjection` 及 `a11y_dispatch_gesture`、`a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`device_admin_lock` 原语
  * 样本哈希与本地归档：`SHA-256: 5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83`（本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Turkish-A11yVpnBanker_5e0eb996bb8b15c4.apk`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Turkish-A11yVpnBanker_5e0eb996bb8b_5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.zip`；原样本归档：`诱骗类调研wiki/corpus/samples/unpacked/5e0eb996bb8b15c4/5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借土耳其国民影视应用 `İnat TV` 侧载投毒

* **行为序列与强迫交互**：
  1. 攻击者利用土耳其在野高需求的免费体育赛事与影视流媒体应用 `"İnat TV"`（俗称 `İnatBox`）作为诱饵马甲，绕过 Google Play 官方商店通过第三方渠道分发包名为 `spiritual.validity.catering` 的恶意 APK（由泄露的 AOSP 测试密钥 `android@android.com` 签名）。
  2. 安装包内置多套针对不同手机品牌（如小米 `miui_access_act.xml`、OPPO 电池白名单 `oppobattery.xml` 及相关图示 `oppo_bty_cn_1.png`/`oppo_bty_cn_2.png`/`oppo_bty_en_2.png`）的引导布局与图示资源，以便在不同 OEM 机型上诱导权限开启。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名与诱导图标文字】**
> * `"İnat TV"` / `"İnatv.2 *** BOX"`（土耳其热门免费影视/体育流媒体应用伪装名称）

#### 阶段 2：应用内土耳其语强迫引导与直跳系统无障碍列表

* **行为序列与强迫交互**：
  1. 用户冷启动应用后，恶意界面直接呈现顶部带有 `"Erişilebilirlik"`（无障碍）标题的引导页，右上角配有灰色的仿系统开关图标及点击手势示意图，暗示用户必须完成开关启用。
  2. 页面中部以深蓝色高对比说明框给出三步操作指引，宣称“为了尽情享受 İnatbox 体验”，必须点击无障碍、进入已下载的服务并启用 `İnatBox`。
  3. 界面下方仅提供唯一深蓝色按钮 `"Etkinleştir"`（启用），无“跳过”或“暂不开启”入口；点击该按钮后，应用直接将用户跳转至系统原生无障碍设置页（`Accessibility`）。
* **真实诱骗原话 / 界面文案**：

> **【应用内引导页土耳其语原话（真机/模拟器实采画面 `5e0eb996bb8b_emu_step1.png`）】**
> * `"Erişilebilirlik"`（无障碍）
> * `"İnatbox keyfini doyasıya yaşamak için etkinleştirmeniz gerekiyor • erişilebilirliğe tıklayın • İndirilen Hizmete Gidin • İnatBox'u etkinleştir"`（为了尽情享受 İnatbox 体验，您需要启用它 • 点击无障碍 • 前往已下载的服务 • 启用 İnatBox）
> * `"Etkinleştir"`（启用）

![阶段 2 实景（本样本真机/模拟器实采画面）：土耳其语“Erişilebilirlik”引导页，展示 `İnat TV` 图标、手势点击示意图、深蓝色三步开启说明框及底部唯一“Etkinleştir”启用按钮](../../../../assets/samples/android/5e0eb996bb8b_emu_step1.png)

#### 阶段 3：系统“已下载的应用”列表中诱导开启无障碍开关

* **行为序列与强迫交互**：
  1. 点击 `"Etkinleştir"` 跳转后，用户进入 Android 系统设置的 `"Accessibility"`（无障碍）页面。
  2. 在 `"DOWNLOADED APPS"`（已下载的应用）分组顶部，系统列出 `"İnat TV"` 服务条目（初始状态为 `Off`）；用户按前一步教学指引点击进入并开启开关后，木马即获得无障碍服务权限。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表展示名称（实采画面 `5e0eb996bb8b_emu_step2.png`）】**
> * `"İnat TV"`（系统“已下载的应用”列表服务条目名）

![阶段 3 实景（本样本真机/模拟器实采画面）：Android 系统无障碍设置页（暗色主题），在“DOWNLOADED APPS”分组下显示“İnat TV (Off)”条目等待用户手动开启](../../../../assets/samples/android/5e0eb996bb8b_emu_step2.png)

#### 阶段 4：无障碍手势自动化、VPN 拦截、设备管理员锁机与网银盗刷

* **行为序列与强迫交互**：
  1. 无障碍服务获权后，木马借助 DEX 中命中的 `a11y_window_content`、`a11y_find_by_id`、`a11y_find_by_text` 实时读取屏幕内容与网银控件树，同时利用 `a11y_dispatch_gesture` 与 `a11y_global_action` 实现模拟点击与全局动作操控。
  2. 样本同步结合 `VpnService` 对设备网络流量与银行风控通信进行劫持或阻断，配合 `READ_SMS`、`READ_CALL_LOG`、`READ_CONTACTS` 与 `MediaProjection` 截屏/录屏能力窃取验证码与敏感数据。
  3. 面对目标银行或支付应用切前台时，木马以高仿全屏 `WebView` 登录框与银行卡信息覆盖层套取账密及卡号/CVV 凭据，并利用 `DeviceAdminReceiver`（`device_admin_lock`）与 `REQUEST_DELETE_PACKAGES` 实施锁机威慑及防卸载对抗，完成自动化资金盗转。
* **真实诱骗原话 / 界面文案**：本阶段银行覆盖层及后续锁机提示文字依赖于运行时动态触发或服务端下发，静态解包与冷启动实采阶段未独立暴露银行覆盖层文本。

![阶段 4 实景（同序列真机参照）：WebView 全屏账号登录覆盖层示例（来自 Chameleon 样本实采：画面显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮及“Forgot password?”链接，第 6 帧跳转至“Document”标题与蓝色三人图标页，用于对照说明目标应用切前台时压栈伪造表单的窃密形态）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列实样提取参照）：银行卡信息窃取 WebView 覆盖层示例（画面显示白底网页“Enter card details”标题、American Express / Visa / MasterCard / Diners Club / Discover / JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮，对应网银盗刷阶段卡号与 CVV 表单形态）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 资源路径伪装（伪目录混淆）**：
  * APK 内部分资源路径被人为改写为以 `AndroidManifest.xml/` 与 `classes.dex/` 为前缀的伪目录路径以干扰常规自动化解包器与静态分析工具，例如：
    * `AndroidManifest.xml/layout/miui_access_act.xml`（小米无障碍引导布局）
    * `AndroidManifest.xml/xml/accessdiecrip.xml`（无障碍服务描述 XML）
    * `classes.dex/layout/oppobattery.xml` 及 `AndroidManifest.xml/drawable/oppo_bty_cn_1.png`、`oppo_bty_cn_2.png`、`oppo_bty_ar_1.jpg`、`oppo_bty_en_2.png`（多语言 OPPO 电池优化/后台保活引导图文）
    * `classes.dex/layout/updateview.xml`（更新诱导布局）
* **泄露 AOSP 密钥与多重权限耦合**：
  * 样本未使用商用加壳（单一 `classes.dex` 共 `3,506,976` 字节），直接采用开源 AOSP 测试签名证书（`android@android.com`）签名，同时在 Manifest 与 DEX 层集齐 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_VPN_SERVICE`、`BIND_INPUT_METHOD`、`MediaProjection` 与短信/通话/通讯录读取权限，并命中 `a11y_dispatch_gesture`、`a11y_global_action`、`device_admin_lock` 等高危 API 调用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本档案为单体在野 Android APK 样本的静态逆向与运行期实采记录（无新增独立外网网页报道）；关联主事件档案：[[事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/wiki/[密码框诱导] Credential Phishing/[事件] 土耳其仿冒HGS高速过路费欠费短信高仿政务网页盗刷银行卡.md)
* **真实下载样本**：
  * `SHA-256: 5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Turkish-A11yVpnBanker_5e0eb996bb8b15c4.apk` ｜ `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Turkish-A11yVpnBanker_5e0eb996bb8b_5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.zip`
  * 本地解包与原始归档路径：[5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5e0eb996bb8b15c4/5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.apk) ｜ [5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5e0eb996bb8b15c4de184678e4cc0b022529d0aaa95e6b42ccf652ff2bd30a83.zip)
