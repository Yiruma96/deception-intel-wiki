# [sample] Android_Hydra_2024Feb_ChromeDualSignedAOSP_NP_bb5c7940（2024-02 Hydra 仿 `Chrome` 银行覆盖木马双证书实样剖析）

* **攻击类型**：密码框诱导 · 仿冒 `Chrome` 浏览器的 Android 银行覆盖与锁屏 PIN 窃密木马（AOSP 测试钥 + 南京 NP 管理器双证书签名 + 空名无障碍服务）
* **活跃时间与地区**：`2024-02-24`（MalwareBazaar 捕获） · 主要面向欧洲移动网银用户群体 · 关联定量指标为单包实样 `3,504,363` 字节（约 3.50 MB），声明 `28` 项权限
* **涉事软件与样本**：
  * **伪装标识与家族**：应用显示名与图标均仿冒 `Chrome`（原始交付文件名 `chrome.apk`） · 所属家族 `Hydra`
  * **包名与组件特征**：随机生成包名 `com.ngdwdilok.ekzxtxuay`（`targetSdk=28`，`28` 项权限，开启无障碍服务 `a11y=1` 与设备管理 `admin=1`，无障碍服务组件名与标签均解析为空串）
  * **双签名证书**：同时携带两份签名证书 Subject——泄露 AOSP 测试密钥（`Email Address: android@android.com, Common Name: Android, Organizational Unit: Android, Organization: Android, Locality: Mountain View, State/Province: California, Country: US`）与中国南京 NP 管理器证书（`Common Name: np, Organizational Unit: np, Organization: np, Locality: 南京, State/Province: 江苏, Country: 中国`）
  * **关键接口与资产**：DEX 命中 `keyguard_pin_check`、`webview_js_interface`、`ACTION_MANAGE_OVERLAY_PERMISSION` 及短信收发原语；包内嵌 `3` 份 HTML/JS 资产
  * **样本哈希**：APK SHA-256 `bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5`（压缩归档 SHA-256 `4a2f9fb9d93a890e9fbdc4082255b840d163eaceb77b3bdcad06061345ea6fa3`）
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hydra_bb5c79401899_bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_bb5c794018995f39.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（仿冒 Chrome 浏览器更新分发）

* **行为序列与强迫交互**：
  1. 攻击者将木马打包为 `chrome.apk` 并赋予经典 Google Chrome 彩色图标，冒充最新版 Chrome 浏览器更新包诱使欧洲目标用户下载并侧载安装（伪包名 `com.ngdwdilok.ekzxtxuay`）。
* **真实诱骗原话 / 界面文案**：原文未披露投递落地页具体文本。

#### 阶段 2：端内强迫交互与四步无障碍引导

* **行为序列与强迫交互**：
  1. 样本启动后弹出全屏白底高仿 Chrome 引导页面，顶部展示彩色 Chrome 图标，宣称「最新版 Chrome 浏览器必须启用无障碍功能才能正常运行」，并列出精确的 4 步开启路径（设置 → 无障碍 → 已安装的服务 → 开启 Chrome）。
  2. 页面底部仅提供唯一蓝色按钮 `GO TO SETTINGS`，无跳过或取消入口；同时顶部持续弹出黑底系统风格通知横幅重复相同的 Chrome 启用警告，形成双通道视觉催促。
* **真实诱骗原话 / 界面文案**：

> **【仿 Chrome 引导页与顶部通知横幅文案（实测截屏原文）】**
> * 顶部通知条：`"Chrome / In order for the latest version of Chrome to work, you w.."`（Chrome / 为使最新版 Chrome 正常工作，您需……）
> * 页面主标题：`"In order for the latest version of Chrome to work, you will need to enable accessibility. Please follow the steps below:"`（为使最新版 Chrome 正常工作，您需要启用无障碍功能。请按以下步骤操作：）
> * 分步操作指令：
>   * `"Step 1 - Go to “Settings”"`（第 1 步 - 前往“设置”）
>   * `"Step 2 - Open “Accessibility”"`（第 2 步 - 打开“无障碍”）
>   * `"Step 3 - Open “Installed Services”"`（第 3 步 - 打开“已安装的服务”）
>   * `"Step 4 - Turn “Chrome” on"`（第 4 步 - 开启“Chrome”）
> * 唯一引导按钮：`"GO TO SETTINGS"`（前往设置）

![阶段 2 实景（本样本实采 · 引导页）：仿 Chrome 四步无障碍开启教学界面（画面实景：白底页顶部为彩色 Chrome 徽标，正文加粗英文提示须启用无障碍功能方可使用最新版 Chrome，下方以横线分隔列出 Step 1 至 Step 4 开启步骤，底部为蓝色“GO TO SETTINGS”按钮）](../../assets/samples/android/bb5c79401899_emu_step1.png)

![阶段 2 实景（本样本实采 · 通知催促态）：顶部叠加黑底 Chrome 通知条的无障碍教学页（画面实景：同款仿 Chrome 无障碍四步教学页顶部弹出黑底通知条，显示“Chrome / In order for the latest version of Chrome to work, you w..”，持续压迫用户点击“GO TO SETTINGS”）](../../assets/samples/android/bb5c79401899_emu_step2.png)

#### 阶段 3：空白无障碍服务隐匿与悬浮窗/设备管理提权

* **行为序列与强迫交互**：
  1. 用户按指示进入系统无障碍设置后，由于样本将无障碍组件名与服务标签均解析为空字符串，系统层面对服务真实身份的视觉呈现被削弱，降低后续排查时的可辨识度。
  2. 获权期间及获权后，木马进一步调用 `ACTION_MANAGE_OVERLAY_PERMISSION` 申请悬浮窗叠层权，并请求激活设备管理器（`admin=1`）阻止用户从常规设置入口卸载应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段系统设置内额外弹窗文本。

#### 阶段 4：锁屏 PIN 窃取与 WebView 网银覆盖收割

* **行为序列与强迫交互**：
  1. 木马在后台监听目标金融应用切前台及设备锁屏状态，调用 `KeyguardManager`（DEX 命中 `keyguard_pin_check`）监测并结合覆盖层窃取受害者设备解锁 PIN 码，同时配合关闭或绕过生物识别验证为远程控制做准备。
  2. 当受害者打开银行应用时，样本通过内嵌 HTML/JS 资产及 `WebView JSInterface` 注入全屏高仿银行登录覆盖层，同步劫持短信收发能力窃取账户凭据与一次性验证码。
* **真实诱骗原话 / 界面文案**：原文未披露运行期远端下发覆盖层的具体银行页面文本。

---

### 真实样本静态逆向与代码对抗特征

* **跨家族“双证书 + 南京 NP”重打包特征**：APK 签名块同时包含泄露的 AOSP 测试密钥（`android@android.com`）与中国南京 NP 管理器证书（`CN=np, L=南京, ST=江苏, C=中国`），反映出黑产二次打包工具链在 `Hydra`、`Coper` 等多个跨国银行木马家族间的通用化复用。
* **空串无障碍组件名与全套网银劫持原语**：包名采用无意义随机字符串 `com.ngdwdilok.ekzxtxuay` 与展示名 `Chrome` 形成强烈冲突，无障碍组件名与标签均解析为空串以隐藏自身；DEX 明文命中 `keyguard_pin_check` 与 `webview_js_interface`，并携带 `3` 份 HTML/JS 覆盖资产及 `28` 项权限（含悬浮窗、设备管理与短信拦截面）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Hydra冒充德国商业银行安全证书教唆关闭Play Protect窃取网银凭据.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar_Live_2026`（首次捕获日期 `2024-02-24`）
  * 完整 SHA-256：`bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5`（归档 ZIP SHA-256：`4a2f9fb9d93a890e9fbdc4082255b840d163eaceb77b3bdcad06061345ea6fa3`）
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Hydra_bb5c79401899_bb5c794018995f39d831214c479d96dad7d51bf34471b0613ea69489e5fc4fd5.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Hydra_bb5c794018995f39.apk`
