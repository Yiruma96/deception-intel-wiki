# [sample] Android_Sova_Chrome_SDK31_18Perms_WipeRansom_b01b74aa（Sova 仿冒 Chrome 的 18 权限无障碍网银覆盖与勒索擦除木马实样剖析）

* **攻击类型**：密码框诱导 · Android 无障碍服务滥用与全屏 WebView 网银/卡密覆盖层木马（兼备会话 Cookie 窃取、短信拦截、防卸载阻断及远程擦除能力）
* **活跃时间与地区**：2022-08-12 首次捕获（MalwareBazaar 归档） · 面向移动网银与金融应用用户的 Android 终端 · 单包实样体积 `2,439,146` 字节（内含 1 个未加壳 DEX，体积 `5,505,316` 字节）
* **涉事软件与样本**：
  * **伪装标识与包名**：桌面显示名 `Chrome` · 伪造包名 `com.gdwicoopc.mlwmelkys`（非官方 `com.android.chrome`） · `targetSdk=31`（Android 12）
  * **所属恶意家族**：`Sova`（防卸载银行覆盖与加密勒索木马）
  * **签名证书 Subject**：`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`（使用公开泄露的 AOSP 测试公钥签名）
  * **权限与能力配置**：Manifest 精简声明 `18` 项权限，启用无障碍服务（`BIND_ACCESSIBILITY_SERVICE`），未在 Manifest 显式注册传统 `DeviceAdminReceiver`（`admin=0`）亦未声明 VPN（`vpn=0`），但 DEX 仍包含 `wipeData`（远程设备擦除）与 `DexClassLoader` 动态加载能力；高危权限与 API 命中 `BIND_ACCESSIBILITY_SERVICE`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`RECEIVE_SMS`、`SEND_SMS`、`AccessibilityService`、`AccessibilityNodeInfo`
  * **样本哈希与交付文件名**：SHA-256 `b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52`（原始交付文件名 `B01B74AAF249D0740F541C081C0C0DE4BF455B4B68F2634FAB6CF8AAFCD95D52.apk`；加密归档包 SHA-256 `edab713fc4e0cff5840744f6ca6628366f8527e98215285d48b5b532acbf5ab7`）
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Sova_b01b74aaf249_b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_b01b74aaf249d074.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：应用伪装与低权限清单落地

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为常见的谷歌浏览器 `Chrome`（包名 `com.gdwicoopc.mlwmelkys`），使用公开泄露的 AOSP 测试公钥完成签名，并将 `targetSdk` 适配至 `31`。
  2. 样本将 AndroidManifest 权限总数压缩至 `18` 项，剥离传统冗余权限与显式 `DeviceAdminReceiver` 注册，以极简清单形态规避静态权限阈值拦截并完成侧载落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段分发页具体话术。

#### 阶段 2：端内诱导开启 Android 无障碍服务

* **行为序列与强迫交互**：
  1. 应用运行后以直白英文提示诱导受害者跳转系统无障碍设置页并开启对应服务授权，从而获取全局窗口事件监听与无障碍节点读取能力。
  2. 结合清单中声明的 `QUERY_ALL_PACKAGES` 权限，木马在后台枚举受害者设备上安装的目标移动网银与支付类应用，为后续覆盖层投递建立监控目标列表。
* **真实诱骗原话 / 界面文案**：

> **【应用内无障碍授权引导文案】**
> * `"Enable accessibility access"`（开启无障碍访问权限）

![阶段 2 实景（同序列参考）：诱导开启 Android 无障碍服务以监测目标网银切入前台的 7 步真机流转（画面实景：由应用引导进入系统 Accessibility 列表并点击 Protezione Cliente 服务详情页，随后弹出“Allow Protezione Cliente to have full control of your device?”系统完全控制授权框，提供 Allow 与 Deny 按钮）](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：目标应用监听与全屏 WebView 账密/卡密覆盖层窃密

* **行为序列与强迫交互**：
  1. 取得无障碍与悬浮窗相关权限后，木马实时捕捉宿主前台窗口包名切换时机；一旦监测到目标网银或金融应用切入前台，立即通过动态加载的 DEX 模块（`DexClassLoader`）拉取或渲染远端 C2 下发的 HTML 注入包。
  2. 注入的恶意全屏 WebView 覆盖层精准压栈在合法应用界面上方，以账号登录或会话超时重登核验名义窃取网银登录凭据，并在同序列多阶段覆盖流中进一步弹出银行卡号与 CVV 绑卡重验表单。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原实样归档记录 `Sova` 在侦测目标金融应用切入前台瞬时压栈 C2 下发的对应银行 HTML 注入包，假借移动网银账户登录、会话超时重登核验与银行卡核验名义诱导受害者提交登录口令及卡密凭据。

![阶段 3 实景（同序列参考 · 登录覆盖层）：目标应用切前台时压栈的通用 WebView 登录表单参照（画面实景：白底网页显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮与底部“Forgot password?”链接，包含软键盘输入及切换后的蓝色群组图标页）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同序列参考 · 二阶段卡密核验）：仿制银行卡信息填写 WebView 覆盖层参照（画面实景：白底网页居中显示“Enter card details”标题、AMEX/VISA/MasterCard/Diners Club/DISCOVER/JCB 卡组织徽标、“Card number”输入框与蓝色“Continue”按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：会话 Cookie 窃取、短信拦截与防卸载对抗

* **行为序列与强迫交互**：
  1. 在采集账密同时，木马利用窃密模块截取已登录金融/Web 会话 Cookie，并借助 `RECEIVE_SMS` 与 `SEND_SMS` 权限拦截银行下发的短信验证码，实现完整资金盗刷闭环。
  2. 为维持长期驻留，木马依托无障碍服务监听并阻断用户进入系统应用卸载与撤权界面（辅以 `REQUEST_DELETE_PACKAGES` 与 `REQUEST_INSTALL_PACKAGES`），同时在 DEX 字节中保留 `wipeData` 远程设备擦除原语与勒索对抗能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳单 DEX 与极简权限结构**：本地实样经 ZIP/AXML/DEX 静态核验为标准未加壳 APK，仅含 1 个 DEX 文件（体积 `5,505,316` 字节，无商用加壳特征），`AndroidManifest.xml` 共声明 `18` 项权限并适配 `SDK 31`。
* **关键权限与高危原语命中**：清单与 DEX 明文命中 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService`、`AccessibilityNodeInfo`、`QUERY_ALL_PACKAGES`、`SYSTEM_ALERT_WINDOW`、`REQUEST_INSTALL_PACKAGES`、`REQUEST_DELETE_PACKAGES`、`RECEIVE_SMS`、`SEND_SMS`；并同时包含 `DexClassLoader`（动态 DEX 加载）与 `wipeData`（远程擦除原语，且未在 Manifest 声明传统 `DeviceAdminReceiver`）。
* **伪造身份与泄露签名证书**：桌面名冒充 `Chrome`，包名 `com.gdwicoopc.mlwmelkys` 与官方包名完全不符，签名证书使用公开泄露的 AOSP 测试证书（`CN=Android, O=Android, Email=android@android.com`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（首次捕获日期 `2022-08-12`）
  * 完整 SHA-256：`b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Sova_b01b74aaf249_b01b74aaf249d0740f541c081c0c0de4bf455b4b68f2634fab6cf8aafcd95d52.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_b01b74aaf249d074.apk`
