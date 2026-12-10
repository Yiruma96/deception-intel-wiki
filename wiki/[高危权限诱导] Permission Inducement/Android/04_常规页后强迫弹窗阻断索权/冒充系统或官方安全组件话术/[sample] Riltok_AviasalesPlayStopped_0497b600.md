# [sample] Riltok 假冒 Aviasales 借循环 Play 服务崩溃弹窗与进程名伪装窃取网银凭据（0497b600）

* **攻击类型**：密码框诱导 · Android 移动银行木马（`Riltok` 家族 · 假系统崩溃弹窗诱导无障碍与设备管理授权 + 目标应用切前台 WebView 账密覆盖层窃密）
* **活跃时间与地区**：2019 年首次捕获 · 面向俄语及欧洲地区机票比价应用用户投放（原档案未披露该单包具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Riltok`
  * **伪装应用与桌面名**：`Aviasales`（仿冒知名机票比价应用；系统无障碍列表服务名为 `Google Services`，设备管理器伪装名称为 `Play Market`）
  * **包名**：`com.aviasalea`
  * **伪造组件与进程标识**：`AdRequestDialog`（配置 `android:process="com.googleplay.activities.AdminRequestDialog"`）；无障碍配置文件 `res/xml/service_conf.xml`；后台及界面组件 `ReviewPermissionsAct`、`WbActivity`、`ComposeSActivity`、`PushSmsReceiver`、`RestartService`
  * **远端落地页 / C2 端点**：`hxxp://185[.]212[.]128[.]192/1324273/bee/avia/index1[.]php?ID=c8fb42ac63dbc690357`（真机实测 `WbActivity` 尝试加载的远端 URL）
  * **核心高危权限**：AndroidManifest 共声明 `25` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`
  * **SHA-256**：`0497b6000a7a23e9e9b97472bc2d3799caf49cbbea1627ad4d87ae6e0b7e2a98`（APK 体积 `1,016,370` 字节；含 `1` 个未加壳 DEX，体积 `2,131,848` 字节）
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Riltok_0497b6000a7a23e9.apk`（历史本地实样库路径 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Riltok__0497b6000a.apk`，真机 UTG 实测目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Riltok__0497b6000a`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 `Aviasales` 投放安装与前置权限铺垫

* **行为序列与强迫交互**：
  1. 攻击者将木马打包为知名机票比价应用 `Aviasales`（包名 `com.aviasalea`）诱导受害者下载侧载安装。
  2. 应用启动时首先触发系统权限复核页 `ReviewPermissionsAct`，集中索取电话（`Phone`）与短信（`SMS`）权限；随后通过透明入口隐藏自身界面，并跳转至 `WbActivity` 尝试加载远端 WebView 落地页 `hxxp://185[.]212[.]128[.]192/1324273/bee/avia/index1[.]php?ID=c8fb42ac63dbc690357`（在无外网真机测试环境下返回 `net::ERR_INTERNET_DISCONNECTED` 报错，并弹出系统旧版 Android 兼容性警告对话框），继而在后台推进短信/RCS 及重启保活相关组件。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装名称与真机实测系统/应用界面文案】**
> * 桌面应用名称：`"Aviasales"`
> * 运行时权限复核页（`ReviewPermissionsAct`）：`"Choose what to allow Aviasales to access"`（选择允许 Aviasales 访问的内容；列出 `"Phone: make and manage phone calls"` 与 `"SMS: send and view SMS messages"`，按钮 `"Cancel"` / `"Continue"`）
> * 旧版兼容性弹窗（`WbActivity` 叠加）：`"Aviasales: This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（Aviasales：此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。）

![阶段 1 实景（本样本真机 UTG 实测）：Aviasales 假包启动后依次经历电话/短信权限复核页（ReviewPermissionsAct）、尝试加载远端落地页失败（WbActivity 显示 Webpage not available）并叠加旧版 Android 兼容警告、以及后续跳转 ComposeSActivity 的 8 帧轨迹](../../../../assets/samples/android/0497b6000a7a_utg_storyboard.png)

#### 阶段 2：后台循环拉起假 Play 服务崩溃框并诱导开启无障碍与设备管理

* **行为序列与强迫交互**：
  1. 当检测到无障碍权限尚未开启时，木马在后台通过定时器反复拉起一个不可取消的假系统崩溃警告弹窗，谎称 Google Play 服务已停止运行并要求用户在菜单中手动重新启用；该对话框仅保留单一确认按钮 `OK`，不提供取消或跳过选项。
  2. 受害者点击 `OK` 后直接跳转至系统无障碍服务列表页。列表中展示的服务名被伪装为系统组件名 `Google Services`，且完全省略用途说明，诱使受害者误以为是在修复 Google Play 服务故障而开启授权。
  3. 一旦取得无障碍授权，木马立即执行 `HOME` 键动作将应用切回后台隐藏，并结合伪装为 `Play Market` 的设备管理器组件（其弹窗 `AdRequestDialog` 进程名伪造成 `com.googleplay.activities.AdminRequestDialog`）阻止后续卸载与撤权。
* **真实诱骗原话 / 界面文案**：

> **【无障碍/设备管理伪装名称】**
> * 系统无障碍列表服务名称：`"Google Services"`（无任何功能描述文本）
> * 系统设备管理器申请名称：`"Play Market"`
>
> **【原文转述话术】**
> * 后台定时器循环拉起的不可取消恐吓弹窗谎称「Google Play 服务已停止，请在菜单中自行启用」，迫使用户点击单一 `OK` 按钮跳转系统无障碍设置页。

#### 阶段 3：监测金融应用切前台并压栈动态 WebView 账密与卡密覆盖层

* **行为序列与强迫交互**：
  1. 获权驻留后台后，木马借助 `AccessibilityService` 持续监听前台应用切换事件。当受害者打开预设目标列表中的移动银行或支付应用时，木马瞬时在其上方压栈全屏 WebView 钓鱼覆盖层，呈现与目标银行高度相似的登录表单，诱导用户输入账号与登录口令。
  2. 在套取第一阶段登录凭据后，同序列覆盖层通常继续串联银行卡详细信息核验表单，诱导受害者补充填写银行卡号、有效期及 CVV 等敏感卡片信息。
* **真实诱骗原话 / 界面文案**：原文未披露本样本远端 C2 活跃下发的具体银行 HTML 覆盖层正文（真机离线测试中 `WbActivity` 加载远端页面因无网络连接仅展示断网报错）。

![阶段 3 实景（同序列机制参照 · 一阶段账密表单）：移动木马侦测目标应用切前台后压栈的全屏 WebView 登录覆盖层机制参照（画面实景：白底网页显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮与底部“Forgot password?”链接，伴随软键盘输入与跳转页面）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同序列机制参照 · 二阶段卡密核验）：网银覆盖层木马套取登录凭据后串联的银行卡信息填写 WebView 覆盖层参照（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：拦截短信/RCS 验证码并外传收割

* **行为序列与强迫交互**：
  1. 配合阶段 1 获取的短信权限及包内 `ComposeSActivity`、`PushSmsReceiver` 等短信/RCS 推送与编辑相关组件，木马在受害者输入银行凭据与卡信息的同时静默拦截银行下发的二次验证短信验证码。
  2. 通过后台 `RestartService` 维持进程存活并持续回传窃取到的账密、银行卡信息与短信验证码，完成资金盗刷与账户接管；设备管理器权限同步阻断用户直接卸载清理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **未加壳 APK 与 Manifest/DEX 高危能力暴露**：
   * 样本未采用商用加壳保护，APK 体积为 `1,016,370` 字节，内部包含 `1` 个未加壳 DEX（`2,131,848` 字节）。AndroidManifest 声明 `25` 项权限，DEX 与 Manifest 明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`。
2. **三元品牌错配与系统进程名伪造**：
   * 应用在三个关键界面分别使用互不相关的品牌身份：桌面图标名为机票平台 `Aviasales`（包名 `com.aviasalea`），无障碍服务列表项伪装为 `Google Services`，设备管理器申请页则伪装为 `Play Market`。
   * 无障碍配置文件 `res/xml/service_conf.xml` 完全省略 `android:description` 字段，导致系统无障碍设置列表仅展示伪造的 `Google Services` 名称而缺失任何风险或用途描述；同时设备管理请求弹窗 `AdRequestDialog` 刻意配置 `android:process="com.googleplay.activities.AdminRequestDialog"`，在进程层面仿冒 Google Play 系统组件，并配合透明启动入口隐藏自身界面。
3. **静态与真机动态分析边界**：
   * 上述权限声明、无障碍/设备管理配置、伪造进程名及断网下 `WbActivity` 请求远端 URL 均已通过本地静态取证与真机实测核验；因真机测试处于断网环境，远端 C2 实际下发的银行覆盖 HTML 内容及在线激活后的无障碍动态重拉链路未在离线环境中触发，需结合在线 C2 捕获或行为沙箱进一步补全。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报道（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md`）。
* **真实下载样本**：
  * **完整 SHA-256**：`0497b6000a7a23e9e9b97472bc2d3799caf49cbbea1627ad4d87ae6e0b7e2a98`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Riltok_0497b6000a7a23e9.apk`
  * **历史本地样本与实测目录**：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Riltok__0497b6000a.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Riltok__0497b6000a`
