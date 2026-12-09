# [sample] Android Alien 银行木马伪装健身应用 Gym and Fitness Trainer 借无障碍与黑屏遮罩注入 WebView 窃密实样

* **攻击类型**：移动银行木马（Mobile Banking Trojan）· 生活健身应用伪装诱导侧载、Android 无障碍服务与设备管理员越界授权、屏幕亮度归零黑屏遮罩及 WebView JS 注入覆盖层凭据窃取
* **活跃时间与地区**：2021-12-15 首次捕获归档（MalwareBazaar 在野样本池；关联欧洲网银覆盖层攻击活动）；原文未披露本单包具体感染量或涉案金额
* **涉事软件与样本**：伪装应用 `Gym and Fitness Trainer`（原始交付文件名 `04.apk`，体积 `1,888,561` 字节）；包名 `com.dream.caution`；恶意家族 `Alien`；签名证书为泄露的 AOSP 测试签名密钥（leaked AOSP testkey）；硬编码开发测试/C2 端点 `hxxp://10[.]237[.]14[.]141:9085/pass/v2/register`（集成 OneSignal 与 Xiaomi 推送保活组件）；AndroidManifest 声明 35 项权限（核心运行时能力含 28 项权限、无障碍服务 `AccessibilityService` / `BIND_ACCESSIBILITY_SERVICE`、设备管理器 `BIND_DEVICE_ADMIN`、通知监听、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`）；SHA-256 `d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Alien_d0c32e4c17de_d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Alien_d0c32e4c17de2950.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与生活场景伪装诱导侧载

* **行为序列与强迫交互**：
  1. 攻击者将银行木马 `Alien` 包装为免费生活健身训练应用 `Gym and Fitness Trainer`（原始交付名 `04.apk`），诱导用户侧载安装。
  2. 区别于直接冒充浏览器或系统安全工具的样本，该伪装利用日常健身课程的低敏生活场景外衣，降低受害者对金融安全与权限越界风险的警惕。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内强迫交互与无障碍/设备管理器越界授权

* **行为序列与强迫交互**：
  1. 安装运行后，一款名义上的健身训练应用在 Manifest 中申报高达 35 项权限，并同时注册无障碍服务、设备管理器与通知监听三大高危组件。
  2. 应用以“需要辅助权限以优化运动提醒”等日常功能诉求为借口，引导用户进入 Android 系统 `Accessibility`（无障碍）设置页，开启完整设备控制权，同时配合设备管理员绑定防止后续被用户手动卸载。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本伪装需要系统辅助权限以优化运动提醒等功能，借此诱导用户开启 Android 无障碍服务与通知监听权限（原有静态取证档案未收录本样本端内逐字弹窗文本）。

![阶段 2 实景（同行为序列真机实拍参照）：Android 系统无障碍设置列表及全控权限警告弹窗流转（示例如 Oscorp 同序列样本由应用引导跳转 Accessibility 列表并弹出“Allow ... to have full control of your device?”授权确认框）](../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：后台静默驻留与黑屏遮罩对抗

* **行为序列与强迫交互**：
  1. 获得高危权限后，木马借助内置的 OneSignal 与 Xiaomi 推送保活组件维持后台长期存活。
  2. 在执行敏感操作或后台交互期间，样本可调用 `screen_brightness_zero` 将设备屏幕亮度压低至零构成黑屏遮罩，并支持通过 `dynamic_dex_loader` 动态加载补充载荷模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：目标应用切前台监测与 WebView JS 覆盖层窃密

* **行为序列与强迫交互**：
  1. 样本依托无障碍服务与 `QUERY_ALL_PACKAGES` 权限持续监测宿主窗口包名切换，一旦检测到目标网银、支付或社交账号应用切入前台，立即触发覆盖层攻击链。
  2. 通过 `webview_js_interface` 与包内嵌 15 份 HTML/JS 注入资产，在目标应用上方渲染全屏高仿 WebView 登录表单及银行卡信息填写页，套取用户登录账号、密码及银行卡敏感凭据。
  3. 同步借助 `READ_SMS`、`RECEIVE_SMS` 与通知监听能力截取短信 OTP 验证码及通讯录信息，并将窃取数据回传至 `hxxp://10[.]237[.]14[.]141:9085/pass/v2/register`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（同行为序列真机实拍参照）：侦测目标应用切前台后压栈的通用 WebView 登录覆盖层（示例如 Chameleon 同序列样本中渲染“Hey, Login Now”“Employee ID”“Next”与“Forgot password?”表单）](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同行为序列包内提取参照）：移动网银覆盖层二阶段银行卡号核验表单（白底网页显示“Enter card details”、各卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **未加壳明文 DEX 结构**：经本地二进制取证校验，该 APK 未检测到商用加壳器，内部包含 1 个明文 `classes.dex`（`2,467,792` 字节），Manifest 权限与核心恶意组件均以明文可读形式存在。
* **极端权限与三高危组件并存**：Manifest 共声明 35 项权限，同时命中无障碍服务（`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`）、设备管理器（`BIND_DEVICE_ADMIN`）与通知监听，并声明 `QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`，与“健身训练”应用身份形成显著的“场景-权限背离”。
* **核心静态恶意原语与内嵌资产**：DEX 明文命中 `screen_brightness_zero`（屏幕亮度归零黑屏遮罩）、`webview_js_interface`（WebView JavaScript 桥接注入）与 `dynamic_dex_loader`（动态 DEX 加载）；APK 资源目录内嵌 15 份 HTML/JS 资产用于构建本地或联动注入表单。
* **签名与测试端点指纹**：采用泄露的 AOSP 测试签名密钥（leaked AOSP testkey）打包；硬编码保留开发测试端点 `hxxp://10[.]237[.]14[.]141:9085/pass/v2/register`（`:9085` 端口风格与同期 `Hydra` 样本一致），并集成 OneSignal 与 Xiaomi 推送组件以增强后台保活。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案无新增独立外部网页报告（本档案为基于本地捕获在野样本的独立静态逆向与结构取证剖析，关联父级背景事件：`[事件] Sturnus借HTML覆盖层与无障碍窃取欧洲网银凭据及加密聊天`）。
* **真实下载样本**：
  * MalwareBazaar 归档：[d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec](https://bazaar.abuse.ch/sample/d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec/)
  * 完整 SHA-256：`d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Alien_d0c32e4c17de_d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Alien_d0c32e4c17de2950.apk`（解包副本：`诱骗类调研wiki/corpus/samples/unpacked/d0c32e4c17de2950/d0c32e4c17de29509486482e515956033a27982c41c54392f9e0ce826840daec.apk`）
