# [sample] Riltok 假冒法国二手平台 Leboncoin 借 StDlgSrs 循环崩溃弹窗与自防撤权窃取网银凭据（e3f77ff0）

* **攻击类型**：密码框诱导 · Android 移动银行木马（`Riltok` 家族 · 常驻服务 `StDlgSrs` 循环假崩溃弹窗诱导无障碍授权 + 自动代点防撤权 + WebView 账密覆盖层窃密）
* **活跃时间与地区**：2019 年首次捕获 · 面向法国及欧洲二手分类广告平台用户投放（原档案未披露该单包具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Riltok`
  * **伪装应用与桌面名**：`Leboncoin`（仿冒法国知名二手交易平台；系统无障碍服务列表名称伪装为 `Google Services`）
  * **包名**：`com.pandar`
  * **核心恶意服务与组件**：常驻弹窗服务 `StDlgSrs`；无障碍配置文件 `res/xml/service_conf.xml`；进程/组件名伪装 `com.googleplay.activities.AdminR...`；页面与行为探测涉及 `ReviewPermissionsAct`、`WbActivity`、`injs.g.GActivity`、`.checkui.ComposeSActivity`
  * **远端落地页 / C2 端点**：`hxxp://185[.]212[.]128[.]152/paymentcenter/login[.]php?id=3bf2f0f3481fc74a389`（真机实测 `WbActivity` 尝试加载的远端登录路径）
  * **核心高危权限**：AndroidManifest 共声明 `24` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`SYSTEM_ALERT_WINDOW`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`
  * **SHA-256**：`e3f77ff093f322e139940b33994c5a57ae010b66668668dc4945142a81bcc049`（APK 体积 `407,430` 字节；含 `1` 个未加壳 DEX，体积 `223,876` 字节）
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Riltok_e3f77ff093f322e1.apk`（历史本地实样库路径 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Riltok__e3f77ff093.apk`，真机 UTG 实测目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Riltok__e3f77ff093`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 `Leboncoin` 投放安装与运行时权限铺垫

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为法国主流二手交易平台 `Leboncoin`（包名 `com.pandar`）向目标地区用户投递，与俄语 `Aviasales` 变体共同构成 Riltok 在俄欧跨语种二手/分类平台外壳上的标准化投放打法。
  2. 安装启动后先经过系统权限复核页 `ReviewPermissionsAct`，要求授予电话（`Phone`）与短信（`SMS`）权限，随后在 `WbActivity` 中尝试加载伪装支付中心登录页 `hxxp://185[.]212[.]128[.]152/paymentcenter/login[.]php?id=3bf2f0f3481fc74a389`（离线真机实测下因断网返回 `Webpage not available` 并弹出旧版 Android 兼容性警告对话框），同时在后台探测并跳转至 `injs.g.GActivity` 与 `.checkui.ComposeSActivity`。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装名称与真机实测系统/应用界面文案】**
> * 桌面应用名称：`"Leboncoin"`
> * 运行时权限复核页（`ReviewPermissionsAct`）：`"Choose what to allow Leboncoin to access"`（选择允许 Leboncoin 访问的内容；列出 `"Phone: make and manage phone calls"` 与 `"SMS: send and view SMS messages"`，按钮 `"Cancel"` / `"Continue"`）
> * 旧版兼容性弹窗（`WbActivity` 叠加）：`"Leboncoin: This app was built for an older version of Android and may not work properly. Try checking for updates, or contact the developer."`（Leboncoin：此应用专为旧版 Android 构建，可能无法正常运行。请尝试检查更新或联系开发者。）

![阶段 1 实景（本样本真机 UTG 实测）：Leboncoin 假包启动后经过电话/短信权限复核（ReviewPermissionsAct）、尝试加载远端 paymentcenter/login.php 失败（WbActivity）并弹出旧版 Android 兼容警告、以及后续探针跳转 injs.g.GActivity 与 ComposeSActivity 的 8 帧轨迹](../../assets/samples/android/e3f77ff093f3_utg_storyboard.png)

#### 阶段 2：常驻服务 `StDlgSrs` 循环弹假崩溃框并逼开 `Google Services` 无障碍

* **行为序列与强迫交互**：
  1. 若无障碍服务尚未开启，常驻后台服务 `StDlgSrs` 会通过定时器反复弹出不可取消的假 Google Play Services 崩溃警告框，对话框仅提供单一 `OK` 按钮，不存在关闭或拒绝入口。
  2. 用户点击 `OK` 后立即被强行跳转至系统无障碍设置页。页面中对应的服务条目被命名为 `Google Services`，且完全省略用途说明文本，与桌面上的 `Leboncoin` 形成完全割裂的双品牌伪装。
  3. 用户一旦授予无障碍权限，木马立刻弹出状态提示将“Google Services 已成功启用”作为结果反馈，随即强行把用户踢回手机桌面；紧接着服务端利用刚获得的无障碍模拟点击能力自动操作设置页条目，完成自启动配置与防撤权加固。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务列表伪装名称】**
> * 系统无障碍列表服务名称：`"Google Services"`（无任何功能描述文本）
>
> **【原文转述话术】**
> * 常驻服务 `StDlgSrs` 反复拉起的不可取消弹窗宣称「Google Play Services 已停止」，诱导用户点击唯一 `OK` 按钮前往启用。
> * 授权成功瞬间弹窗/提示反馈「Google Services 已成功启用」，借系统组件名掩盖后续踢回桌面与自启防撤权操作。

#### 阶段 3：监测前台银行应用并压栈动态 WebView 登录与卡密覆盖层

* **行为序列与强迫交互**：
  1. 借助无障碍权限实时感知前台窗口变化，一旦侦测到法国或欧洲目标银行、支付应用进入前台，木马即调用悬浮与注入能力在真实应用上方弹出全屏 WebView 钓鱼页（或串联 `injs.g.GActivity` 与远端加载页）。
  2. 首阶段诱导受害者输入银行账户与密码，随后衔接二阶段银行卡详情校验表单窃取卡号、有效期及安全码等完整支付凭据。
* **真实诱骗原话 / 界面文案**：原文未披露本样本远端 C2 活跃下发的具体银行 HTML 覆盖层正文（真机离线测试中 `WbActivity` 访问 `paymentcenter/login.php` 因断网返回 `net::ERR_INTERNET_DISCONNECTED`）。

![阶段 3 实景（同序列机制参照 · 一阶段账密表单）：移动木马侦测目标应用切前台后压栈的全屏 WebView 登录覆盖层机制参照（画面实景：白底网页显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮与底部“Forgot password?”链接，伴随软键盘输入与跳转页面）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 3 实景（同序列机制参照 · 二阶段卡密核验）：网银覆盖层木马套取登录凭据后串联的银行卡信息填写 WebView 覆盖层参照（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

#### 阶段 4：自动防撤权加固、短信拦截与盗刷收割

* **行为序列与强迫交互**：
  1. 在利用无障碍权限自动点击系统设置完成自启和防撤权的同时，木马结合 `BIND_DEVICE_ADMIN` 锁死卸载路径，阻止受害者移除恶意应用。
  2. 依托 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 与 `.checkui.ComposeSActivity` 等组件静默截取并外传银行短信验证口令，将登录账密、银行卡数据与短信 OTP 汇聚至控制端完成盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **轻量化未加壳 APK 与明文高敏权限**：
   * 样本未加壳，APK 体积仅 `407,430` 字节，内部包含 `1` 个未加壳 DEX（`223,876` 字节）。AndroidManifest 声明 `24` 项权限，明文检出 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`SYSTEM_ALERT_WINDOW`。
2. **品牌割裂伪装与无障碍描述缺失**：
   * 桌面伪装名称为法国二手平台 `Leboncoin`（包名 `com.pandar`），而系统无障碍服务列表项名称则为 `Google Services`，二者分属互不相关的品牌体系；同时 `res/xml/service_conf.xml` 完全省略 `android:description`，使系统授权页不显示任何风险与用途提示。
   * 多个内部组件及进程名称被伪造为 `com.googleplay.activities.AdminR...` 等近似系统组件标识，用于逃避人工核查。
3. **静态与真机动态分析边界**：
   * 安装包权限、服务配置、`StDlgSrs` 触发机制及 `WbActivity` 尝试访问的 `hxxp://185[.]212[.]128[.]152/paymentcenter/login[.]php?id=3bf2f0f3481fc74a389` 地址已通过静态取证与真机 UTG 核实；因离线实测环境无法连通远端服务器，`StDlgSrs` 在线活跃下的持续弹窗循环与银行 HTML 注入包完整渲染画面需在可控联网沙箱中进一步触发验证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报道（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Riltok与Copybara欧洲分类广告与银行令牌覆盖木马：假Play服务崩溃恐吓与运行期动态换标HTML.md`）。
* **真实下载样本**：
  * **完整 SHA-256**：`e3f77ff093f322e139940b33994c5a57ae010b66668668dc4945142a81bcc049`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Riltok_e3f77ff093f322e1.apk`
  * **历史本地样本与实测目录**：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Riltok__e3f77ff093.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\02_跑通有UTG但未触发无障碍\Riltok__e3f77ff093`
