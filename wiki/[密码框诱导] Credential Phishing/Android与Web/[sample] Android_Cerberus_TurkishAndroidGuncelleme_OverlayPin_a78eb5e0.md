# [sample] Android Cerberus 土耳其语系统更新伪装（Android Güncelleme）锁屏 PIN 窃取与网银覆盖木马实样（a78eb5e0）

* **攻击类型**：移动网银覆盖层钓鱼与设备锁屏凭据窃取（Android 无障碍服务滥用 + 伪系统更新诱骗 + 设备管理器防卸载 + 屏幕调黑掩护 + 全屏 WebView 覆盖注入）
* **活跃时间与地区**：2023-12-05（首次捕获） · 土耳其（瞄准土耳其移动银行用户） · 单包实样取证
* **涉事软件与样本**：伪装应用「`Android Güncelleme`」（安卓更新） · 包名 `com.share.seed` · 目标版本 `SDK 30` · 恶意家族 `Cerberus` · 签名证书 Subject `Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`（泄露 AOSP 测试密钥） · 声明 28 项（Manifest 实测 35 项）权限，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`（`ACTION_MANAGE_OVERLAY_PERMISSION`）、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO`、`REQUEST_INSTALL_PACKAGES` · 无障碍服务类 `com.lizard.ketchup.xvrcwxapn.ctld` · 原始交付文件名 `base.apk`（体积 `1,793,026` 字节） · SHA-256 `a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81`（加密归档 SHA-256 `29e5337d024e3888ae414272bf00c91e418276dde867209b7a56e98f362281ed`） · 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Cerberus_a78eb5e01531b42d.apk`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Cerberus_a78eb5e01531_a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统更新诱装落地

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK 伪装为土耳其语「`Android Güncelleme`」（安卓更新），原始交付文件名为 `base.apk`（包名 `com.share.seed`，`SDK 30`），并使用公开泄露的 AOSP 测试密钥对安装包签名。
  2. 诱骗目标土耳其用户侧载安装该应用后，入口以系统更新组件外观隐匿真实银行木马意图。
* **真实诱骗原话 / 界面文案**：

> **【桌面应用名称伪装文案】**
> * `"Android Güncelleme"`（安卓更新）

#### 阶段 2：诱导进入系统无障碍设置并启用伪装服务

* **行为序列与强迫交互**：
  1. 应用启动后引导受害者前往系统「无障碍服务」列表（土耳其语界面为 `Erişilebilirlik Hizmeti` → `İndirilen Hizmetler`，英文系统界面为 `Accessibility` → `DOWNLOADED APPS`）。
  2. 在本机实测的土耳其语无障碍页面中，界面呈现「`Erişilebilirliği Başlat (Açmazsanız Çalışmaz)`」条目与底部居中的圆形向右箭头（`>`）引导遮罩，提示用户若不开启无障碍服务则应用无法运行；在英文系统无障碍页面中，该服务直接显示为绿色 Android 机器人图标的 `Android Güncelleme`（初始状态为 `Off`）。
  3. 同步通过 `ACTION_MANAGE_OVERLAY_PERMISSION` 申请悬浮窗权限，为后续全屏覆盖层注入与锁屏遮罩提供权限基础。
* **真实诱骗原话 / 界面文案**：

> **【土耳其语无障碍引导提示与服务名称】**
> * `"Erişilebilirliği Başlat (Açmazsanız Çalışmaz)"`（启动无障碍（若不开启将无法工作））
> * `"Android Güncelleme"`（安卓更新）

![阶段 2 实景（本机实拍）：土耳其语系统无障碍设置页 Erişilebilirlik Hizmeti，已下载服务中显示 Erişilebilirliği Başlat (Açmazsanız Çalışmaz) 且底部叠加圆形箭头引导提示](../../assets/samples/android/a78eb5e01531_emu_step1.png)

![阶段 2 实景（本机实拍）：英文版系统 Accessibility 设置页，DOWNLOADED APPS 栏下伪装显示绿色机器人图标的 Android Güncelleme 服务项](../../assets/samples/android/a78eb5e01531_emu_step2.png)

#### 阶段 3：设备管理防卸载与屏幕调黑掩护

* **行为序列与强迫交互**：
  1. 无障碍服务 `com.lizard.ketchup.xvrcwxapn.ctld` 获权后，结合 `BIND_DEVICE_ADMIN` 设备管理器权限锁定防卸载机制，阻断用户从常规入口移除恶意软件。
  2. 在运行期利用 `DexClassLoader` 动态加载载荷，并触发 `screen_brightness_zero` 能力将屏幕亮度调至零黑屏，在掩盖屏幕画面变化的同时在后台静默执行自动化操作与敏感权限收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：锁屏凭据窃取、网银 WebView 覆盖与短信收割

* **行为序列与强迫交互**：
  1. 木马调用 `keyguard_pin_check` 机制在无障碍获权后拦截或诱导输入设备锁屏解锁凭据（禁用生物识别或注入锁屏覆盖层），获取受害者设备解锁密码。
  2. 持续监测前台窗口包名切换，当目标土耳其移动网银 App 切入前台时，通过 `webview_js_interface` 压栈全屏 WebView 钓鱼覆盖层窃取银行账号与登录口令。
  3. 同步利用 `READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS`、`RECORD_AUDIO` 与 `REQUEST_INSTALL_PACKAGES` 等高危权限截获短信双因素验证码、窃取通讯录与环境录音，并支持下发后续恶意安装包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（同序列机制参照 · 非本样本实拍）：同行为序列锁屏口令/凭据诱导参照流程（画面实景：多帧展示系统权限复核、旧版兼容弹窗以及挂锁图标配 Choose passphrase / Repeat passphrase 口令输入页）](../../assets/samples/android/4e0bcfc83f8a_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **基础包体与签名信息**：包名 `com.share.seed`，原始文件名 `base.apk`，`targetSdk 30`，采用公开泄露的 AOSP 测试证书签名（`CN=Android, O=Android, OU=Android, L=Mountain View, ST=California, C=US, Email=android@android.com`）。
* **DEX 与未加壳静态结构**：APK 内含 1 个未加壳标准 `classes.dex`（总计 `3,700,740` 字节，无商用加壳特征），Manifest 与 DEX 字节明文可读。
* **组件命名与身份伪装**：桌面与系统无障碍服务对外统一显示为系统更新名称 `Android Güncelleme`，而 Manifest 声明的无障碍服务内部类名为随机英文词组合 `com.lizard.ketchup.xvrcwxapn.ctld`。
* **高危原语与权限矩阵**：
  * DEX 明文命中四大核心原语：`dynamic_dex_loader`（`DexClassLoader` 动态加载）、`keyguard_pin_check`（锁屏凭据校验/窃取）、`screen_brightness_zero`（屏幕亮度归零黑屏掩护）、`webview_js_interface`（WebView JS 桥接注入）。
  * Manifest 声明 28 项（实测解析 35 项）权限与组件，核心高危项包括 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`（`ACTION_MANAGE_OVERLAY_PERMISSION`）、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`RECORD_AUDIO` 与 `REQUEST_INSTALL_PACKAGES`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部权威网页报告链接（本档案基于 `MalwareBazaar` 在野实样及本地 APK Manifest/DEX 静态取证与模拟器实测构建，同族参考事件为 `[事件] Asacub借钓鱼短信诱装并覆盖俄罗斯网银登录界面窃取账密`）。
* **真实下载样本**：
  * 样本家族：`Cerberus`（`MalwareBazaar_Live_2026` 样本池）
  * 完整 SHA-256：`a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Cerberus_a78eb5e01531b42d.apk`
  * 本地加密归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Cerberus_a78eb5e01531_a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.zip`（归档 SHA-256：`29e5337d024e3888ae414272bf00c91e418276dde867209b7a56e98f362281ed`）
  * 本地语料归档路径：`诱骗类调研wiki/corpus/samples/unpacked/a78eb5e01531b42d/a78eb5e01531b42d8380be1d6a507f10610c95557716bb2173b331f80e7d2d81.apk`
