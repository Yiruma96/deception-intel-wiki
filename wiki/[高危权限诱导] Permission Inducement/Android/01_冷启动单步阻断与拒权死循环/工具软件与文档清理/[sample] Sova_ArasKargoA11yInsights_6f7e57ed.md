# [sample] Sova 假冒土耳其快递 Aras Kargo 盗用微软无障碍工具说明诱导授权与网银窃密（6f7e57ed）

* **攻击类型**：密码框诱导 · Android 移动银行木马（`Sova` 家族 · 冒用快递品牌外壳 + 假浏览器更新三步教学 + 盗用微软 `Accessibility Insights` 合规文案诱开无障碍 + WebView 覆盖层窃密）
* **活跃时间与地区**：2023 年捕获（来源池 `MalwareBazaar_2022_2026`）· 面向土耳其地区快递与移动银行用户投放（原档案未披露该单包具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意家族**：`Sova`
  * **伪装应用与桌面名**：`Aras Kargo`（冒用土耳其真实快递物流品牌；系统无障碍服务列表项同样命名为 `Aras Kargo`，而引导页又混用浏览器更新与微软无障碍扫描工具描述）
  * **包名**：`com.armed.little`
  * **核心恶意组件与资产**：引导页组件 `AccessibilityGuideAc`；加密载荷动态加载机制 `DexClassLoader`；无障碍服务及系统权限组件；包内嵌 `3` 份 HTML/JS 资产
  * **核心高危权限**：AndroidManifest 共声明 `35` 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`
  * **SHA-256**：`6f7e57ed7239905fafc3947160b5fc89ad615772d2a694299999d2fe080453f4`（APK 体积 `5,171,410` 字节；含 `2` 个未加壳 DEX，体积共 `2,380,112` 字节）
  * **本地归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_6f7e57ed7239905f.apk`（历史本地实样库路径 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__6f7e57ed72.apk`，真机 UTG 实测目录 `c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__6f7e57ed72`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 `Aras Kargo` 投放与冷启动解密载荷

* **行为序列与强迫交互**：
  1. 攻击者将 Sova 银行木马伪装为土耳其快递物流应用 `Aras Kargo`（包名 `com.armed.little`），诱导用户侧载安装。
  2. 应用以全屏空壳 Launcher 冷启动后，通过 `DexClassLoader` 动态加载加密 DEX 载荷，先弹出伪造的系统检查进度提示（`Checking`），同时在系统通知栏持续常驻标题为 `Update app accesses` 的激活横幅，催促用户立即启用访问权限。
* **真实诱骗原话 / 界面文案**：

> **【桌面伪装名称与顶部常驻通知横幅原文】**
> * 桌面应用名称：`"Aras Kargo"`
> * 系统通知横幅：`"Update app accesses"` / `"Enable access for \"Aras Kargo\""` / 动作按钮 `"Activate"`（更新应用访问权限 / 为 "Aras Kargo" 启用访问权限 / 激活）
>
> **【原文转述话术】**
> * 载荷解密前先弹出伪装成系统例行检查（`Checking`）的对话框铺垫可信度。

#### 阶段 2：假「浏览器更新成功」三步引导页锁死诱导进入无障碍设置

* **行为序列与强迫交互**：
  1. 应用随即拉起本地 HTML 引导页 `AccessibilityGuideAc`，在页面中部谎称 `Browser updated successfully`，要求用户必须点击蓝色 `CONTINUE` 按钮并按下方三步指引开启服务，同时底部叠加悬浮 Toast 再次催促授权。
  2. 该引导页无任何跳过或取消出口，用户点击 `CONTINUE` 后即被直接跳转至系统无障碍设置列表。
* **真实诱骗原话 / 界面文案**：

> **【本地 HTML 引导页与悬浮提示逐字原文】**
> * 标题与状态：`"Welcome to Aras Kargo"` / `"Browser updated successfully"`（欢迎使用 Aras Kargo / 浏览器更新成功）
> * 核心诱导正文：`"To use this application, click the \"Continue\" button and then enable Aras Kargo services."`（要使用此应用，请点击“Continue”按钮，然后启用 Aras Kargo 服务。）
> * 三步教学列表：
>   * `"1 Open settings"`（1 打开设置）
>   * `"2 Select Accessibility"`（2 选择无障碍）
>   * `"3 Slide the switch to enable"`（3 滑动开关以启用）
> * 按钮与悬浮提示：`"CONTINUE"`；底部 Toast `"Enable access for \"Aras Kargo\""`

![阶段 2 实景（本样本真机 UTG 实测单帧）：AccessibilityGuideAc 引导页叠加顶部常驻通知横幅“Update app accesses / Enable access for "Aras Kargo"”、正文“Browser updated successfully”与三步开启无障碍指引及底部“CONTINUE”按钮](../../../../assets/samples/android/6f7e57ed7239_raw_frame.png)

#### 阶段 3：盗用微软 `Accessibility Insights` 说明洗白无障碍权限并叠加设置指引

* **行为序列与强迫交互**：
  1. 进入系统 `Accessibility` -> `DOWNLOADED APPS` 列表后，用户看到的条目名称与桌面应用完全一致（`Aras Kargo`），难以察觉高危第三方木马风险。
  2. 点击进入服务详情页后，系统展示的 `android:description` 说明文本直接抄袭微软开源无障碍检测工具 `Accessibility Insights` 的合规描述，谎称该服务仅用于「扫描设备上的无障碍问题」，以此掩盖无障碍全控风险；木马同时在设置页叠加悬浮指引遮罩促使用户滑动授权开关。
  3. 在真机 UTG 实测拒权（点击 `Deny`）并返回后，木马未提供退出路径，受害者被持续死锁回 `Welcome to Aras Kargo` 诱骗引导页（+2.0s 及 +10.5s 探针仍滞留同一界面），通知横幅继续保留催促授权。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务详情页抄袭描述逐字原文】**
> * 服务列表名称：`"Aras Kargo"`（使用 `@string/app_name` 与桌面应用同名）
> * 服务说明正文（`android:description`）：`"Service allows Accessibility for Android to scan your device for accessibility issues."`（该服务允许 Android 无障碍功能扫描您的设备以排查无障碍问题。）

![阶段 3 实景（本样本真机 UTG 实测 8 帧全链路）：从 AccessibilityGuideAc 引导页跳转系统无障碍列表与服务详情页（显示盗用自微软 Accessibility Insights 的“scan your device for accessibility issues”说明），以及拒权返回后死锁于诱骗引导页的完整交互轨迹](../../../../assets/samples/android/6f7e57ed7239_utg_storyboard.png)

#### 阶段 4：监测金融应用切前台覆盖窃密与多维数据收割

* **行为序列与强迫交互**：
  1. 一旦受害者授予无障碍权限，Sova 木马即转入后台持续监控前台应用切换，当目标银行或支付软件打开时，利用无障碍与悬浮覆盖能力在其上方压栈全屏 WebView 钓鱼表单，分阶段诱导输入网银登录凭据与银行卡敏感信息。
  2. 结合 Manifest 声明的 `READ_SMS`、`RECEIVE_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`REQUEST_INSTALL_PACKAGES` 及 `BIND_DEVICE_ADMIN` 权限，木马进一步截获短信验证码、窃取联系人及浏览器会话 Cookie 并维持防卸载驻留。
* **真实诱骗原话 / 界面文案**：原文未披露远端下发银行覆盖层表单的具体逐字正文。

![阶段 4 实景（同序列机制参照 · 一阶段账密表单）：移动木马侦测目标应用切前台后压栈的全屏 WebView 登录覆盖层机制参照（画面实景：白底网页显示“Hey, Login Now”标题、“Employee ID”输入框、蓝色“Next”按钮与底部“Forgot password?”链接，伴随软键盘输入与跳转页面）](../../../../assets/samples/android/b8ea74902684_utg_storyboard.png)

![阶段 4 实景（同序列机制参照 · 二阶段卡密核验）：网银覆盖层木马套取登录凭据后串联的银行卡信息填写 WebView 覆盖层参照（画面实景：白底网页显示“Enter card details”标题、American Express/Visa/MasterCard/Diners Club/Discover/JCB 卡组织图标、“Card number”输入框与蓝色“Continue”按钮）](../../../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

1. **双 DEX 与加密动态加载结构**：
   * 样本 APK 体积 `5,171,410` 字节，无商用加壳特征，包含 `2` 个未加壳 DEX（总计 `2,380,112` 字节）及 `3` 份内嵌 HTML/JS 资产；核心功能载荷经加密存储并通过 `DexClassLoader` 在运行期动态加载解密。
   * AndroidManifest 声明 `35` 项权限，明文检出 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_INSTALL_PACKAGES`。
2. **跨语境语义拼凑与合规描述抄袭**：
   * 应用桌面外壳冒用土耳其快递平台 `Aras Kargo`（包名 `com.armed.little`），本地 HTML 引导页却写着 `Browser updated successfully`，而无障碍详情页的 `android:description` 又直接照搬微软良性开源工具 `Accessibility Insights` 的说明文本（`"Service allows Accessibility for Android to scan your device for accessibility issues."`），以此对抗基于文本特征的浅层权限描述检测。
3. **真机实测与静态分析边界**：
   * 本样本在真机 UTG 实测中已完整复现 `AccessibilityGuideAc` 引导页、系统无障碍列表与服务详情页展示，以及拒权返回后被锁死在诱骗页面的闭环行为；因测试环境中未主动点击同意无障碍授权且处于离线状态，后续动态 C2 下发的银行覆盖层 HTML 渲染与 Cookie 窃取/防卸载操作主要依据样本组件静态命中与 Sova 家族同序行为归纳。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无独立外部网页报道（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Sova_v5防卸载Cookie窃取与勒索加密Android银行木马.md`）。
* **真实下载样本**：
  * **完整 SHA-256**：`6f7e57ed7239905fafc3947160b5fc89ad615772d2a694299999d2fe080453f4`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Sova_6f7e57ed7239905f.apk`
  * **历史本地样本与实测目录**：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\android\样本库\恶意样本\Sova__6f7e57ed72.apk`、`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\调研结果\01_实测应用分析\恶意应用\01_复现无障碍页面\Sova__6f7e57ed72`
