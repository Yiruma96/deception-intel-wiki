# [sample] Sova 假冒 Chrome 更新并按机型定制三步无障碍教学与伪安全弹窗窃密（bbaf483c）

* **攻击类型**：密码框诱导 · Android 移动银行木马（`Sova` 家族 · 伪装 Chrome 更新本地 HTML + 按手机厂商定制三步无障碍教学 + 假安全护盾弹窗诱导授权 + WebView 覆盖层窃密）
* **活跃时间与地区**：2023 年捕获 · 面向国产及海外多品牌 Android 机型用户广泛投放（原档案未披露该单包具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Sova`
  * **伪装应用与桌面名**：`Chrome`（仿冒 Google Chrome 浏览器更新及系统无障碍服务）
  * **包名与内部命名空间**：包名 `com.crop.horse`；代码内部含重打包命名空间 `by.onliner.catalog`
  * **核心恶意组件与资产**：引导页组件 `AccessibilityGuideAc`；包内嵌 `4` 份本地 HTML/JS 引导资产（含按手机 ROM 品牌分流的三步教学页）；加密 DEX 核心跳转载荷
  * **核心高危权限与配置**：AndroidManifest 共声明 `35` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`；无障碍服务配置启用 `canRetrieveWindowContent`、`canPerformGestures`、`typeAllMask` 等全控能力
  * **SHA-256**：`bbaf483c2b6f67f22eb6e1fa00f200e9c1e201b0110070acaefd416cf846b1aa`（APK 体积 `4,962,211` 字节；含 `2` 个未加壳 DEX，体积共 `2,299,160` 字节）
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_bbaf483c2b6f67f2.apk`（历史本地实样库路径 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__bbaf483c2b.apk`，真机 UTG 实测目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__bbaf483c2b`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 `Chrome` 更新投放与冷启动数据保护恐吓铺垫

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为桌面名称 `Chrome` 的假浏览器更新安装包（底层包名为随机无关的 `com.crop.horse`），诱骗用户侧载安装。
  2. 冷启动后，应用利用系统通知栏持续推送 `Update app accesses` 横幅催促开启权限，同时结合「开启无障碍才能保护数据」的假安全防护提示制造紧迫感；真正驱动权限强跳的核心逻辑藏于加密 DEX 载荷中。
* **真实诱骗原话 / 界面文案**：

> **【顶部常驻通知横幅原文】**
> * `"Update app accesses"` / `"Enable access for \"Chrome\""` / 动作按钮 `"Activate"`（更新应用访问权限 / 为 "Chrome" 启用访问权限 / 激活）
>
> **【原文转述话术】**
> * 伴随引导流程弹出「开启无障碍才能保护数据」的伪安全防护提示，以保护隐私数据为由逼迫用户配合授信。

#### 阶段 2：本地 HTML 假「浏览器更新成功」与按机型定制三步无障碍教学

* **行为序列与强迫交互**：
  1. 启动后即在 `AccessibilityGuideAc` 渲染本地 HTML WebView 欢迎页，首页顶部带有 Chrome 图标并宣称 `Browser updated successfully`，要求用户点击蓝色 `CONTINUE` 按钮完成所谓「启用 Chrome 服务」。
  2. 样本内嵌多套按手机 ROM 品牌分流定制的三步教学卡片，以极简步骤列表降低不同品牌手机用户的操作门槛；该页面无退出或跳过按钮，点击 `CONTINUE` 即强行跳转系统无障碍设置。
* **真实诱骗原话 / 界面文案**：

> **【本地 HTML 引导页逐字原文】**
> * 标题与状态：`"Welcome to Chrome"` / `"Browser updated successfully"`（欢迎使用 Chrome / 浏览器更新成功）
> * 核心诱导正文：`"To use this application, click the \"Continue\" button and then enable Chrome services."`（要使用此应用，请点击“Continue”按钮，然后启用 Chrome 服务。）
> * 三步教学列表：
>   * `"1 Open settings"`（1 打开设置）
>   * `"2 Select Accessibility"`（2 选择无障碍）
>   * `"3 Slide the switch to enable"`（3 滑动开关以启用）
> * 确认按钮：`"CONTINUE"`

![阶段 2 实景（本样本真机 UTG 实测单帧）：AccessibilityGuideAc 展示假冒 Chrome 欢迎页“Browser updated successfully”及三步无障碍引导步骤，顶部常驻通知栏提示“Enable access for "Chrome"”](../../../../assets/samples/android/bbaf483c2b6f_raw_frame.png)

#### 阶段 3：系统列表冒充 `Chrome` 与借用「扫描无障碍问题」说明完成诱权

* **行为序列与强迫交互**：
  1. 跳转系统 `Accessibility` 设置页后，恶意无障碍服务在 `DOWNLOADED APPS` 下直接以 `Chrome` 名义显示（配以 Chrome 图标）。
  2. 点入详情页后，服务描述文本盗用通用良性扫描工具话术（`"Service allows Accessibility for Android to scan your device for accessibility issues."`），彻底掩盖其配置文件中实际申请的 `canRetrieveWindowContent`（窗口内容读取）、`canPerformGestures`（手势模拟）与 `typeAllMask`（全事件监听）高危能力，并在设置页配合叠加指引条诱使开启开关。
  3. 在真机 UTG 实测拒权（`Deny`）后，用户被立刻弹回并死锁在 `Welcome to Chrome / Browser updated successfully` 引导页（+2.0s 与 +10.5s 探针仍无退出路径），通知栏横幅持续驻留催促激活。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务详情页伪装描述逐字原文】**
> * 系统列表服务名称：`"Chrome"`
> * 服务说明正文（`android:description`）：`"Service allows Accessibility for Android to scan your device for accessibility issues."`（该服务允许 Android 无障碍功能扫描您的设备以排查无障碍问题。）

![阶段 3 实景（本样本真机 UTG 实测 8 帧全链路）：从“Welcome to Chrome”三步引导页跳转系统无障碍列表与服务详情页（显示“scan your device for accessibility issues”伪装描述），并在拒权返回后被锁死于诱骗引导页的完整轨迹](../../../../assets/samples/android/bbaf483c2b6f_utg_storyboard.png)

#### 阶段 4：监测银行与社交应用切前台、覆盖窃密及防卸载驻留

* **行为序列与强迫交互**：
  1. 取得无障碍与设备管理器权限后，木马持续监听前台应用切换，针对移动银行应用与特定社交软件实施定向监听；一旦目标银行应用切至前台，即加载高仿 WebView 登录覆盖层与银行卡信息核验表单窃取账密与卡片信息。
  2. 依托 `READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES` 等权限截获短信验证码、窃取联系人与本地凭据/Cookie，并借助 `BIND_DEVICE_ADMIN` 与自动点击阻止用户撤权或卸载。
* **真实诱骗原话 / 界面文案**：原文未披露远端动态下发银行覆盖层页面的具体逐字正文。

![阶段 4 实景（同序列机制参照 · 一阶段账密表单）：移动木马侦测目标应用切前台后压栈的全屏 WebView 登录覆盖层机制参照（画面实景：白底网页显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮与底部“Forgot password?”链接，伴随软键盘输入与跳转页面）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列机制参照 · 二阶段卡密核验）：网银覆盖层木马套取登录凭据后串联的银行卡信息填写 WebView 覆盖层参照（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

1. **重打包包名错配与加密 DEX 载荷**：
   * 样本 APK 体积 `4,962,211` 字节，含 `2` 个未加壳 DEX（总计 `2,299,160` 字节）及 `4` 份内嵌 HTML/JS 资产。安装包声明名称为 `Chrome`，包名却为 `com.crop.horse`，且内部残留重打包代码命名空间 `by.onliner.catalog`，真正驱动恶意跳转与注入的核心逻辑藏于加密加载的载荷中。
   * AndroidManifest 声明 `35` 项权限，明文检出 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`。
2. **高危无障碍能力与无害化描述的极端反差**：
   * 无障碍服务配置申请了 `canRetrieveWindowContent`、`canPerformGestures` 与 `typeAllMask` 等几乎等同接管屏幕与输入的全控权限，但在 `android:description` 中却伪装成仅用于设备无障碍排查的通用工具文案（`"Service allows Accessibility for Android to scan your device for accessibility issues."`）。
   * 按不同手机厂商 ROM 定制的多套三步教学 HTML 资源有效提升了异构机型上的受骗授权率。
3. **真机实测与静态分析边界**：
   * 真机 UTG 已直接实测验证伪造 `Chrome` 更新引导页、系统无障碍列表/详情页展示及拒权锁死循环；加密载荷在联网授信后触发的动态银行 HTML 覆盖与社交监听细节则基于静态组件分析及 Sova 家族同序行为总结。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报道（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md`）。
* **真实下载样本**：
  * **完整 SHA-256**：`bbaf483c2b6f67f22eb6e1fa00f200e9c1e201b0110070acaefd416cf846b1aa`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_bbaf483c2b6f67f2.apk`
  * **历史本地样本与实测目录**：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__bbaf483c2b.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__bbaf483c2b`
