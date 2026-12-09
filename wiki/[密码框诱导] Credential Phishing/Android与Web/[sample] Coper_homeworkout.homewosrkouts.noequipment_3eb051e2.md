# [sample] Coper 家族重打包健身应用伪装 Chrome 更新与网银覆盖木马（homeworkout.homewosrkouts.noequipment / 3eb051e2）

* **攻击类型**：密码框诱导 · 合法应用重打包伪装浏览器更新与移动网银 WebView 覆盖层窃密（Repackaged Trojan / Mobile Banking Overlay）
* **活跃时间与地区**：首次捕获于 2025-10-17 21:42:54（MalwareBazaar 标签及文件名 `ChromeG++ncelleme.apk` 指向 `TUR` 土耳其语区，"Güncelleme" 即土耳其语“更新”）· 原始文件体积 2,999,243 字节（未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * 伪装应用与文件名：`Chrome`（`ChromeG++ncelleme.apk`）
  * 应用包名：`homeworkout.homewosrkouts.noequipment`（疑为利用重打包工具将恶意载荷混入既有健身应用包体，`minSdk=26` / `targetSdk=28`，已签名 `signed`）
  * 恶意家族与关联标签：`Coper` / `coper` / `Octo`
  * 高危权限（共声明 30 项权限，关键高危权限含）：`android.permission.CALL_PHONE`、`android.permission.FOREGROUND_SERVICE`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.READ_SMS`、`android.permission.RECEIVE_SMS`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.SEND_SMS`
  * 样本 SHA-256：`3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04`
  * 本地样本归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_3eb051e277e7_3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_3eb051e277e74d61.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 Chrome 浏览器更新诱导侧载与首启索权

* **行为序列与强迫交互**：
  1. 攻击者以土耳其语文件名 `ChromeG++ncelleme.apk`（Chrome 更新）投递安装包，并将应用桌面显示名设为 `Chrome`，利用系统级浏览器更新借口降低用户戒心；同时底层包名沿用拼写变形的 `homeworkout.homewosrkouts.noequipment`，并残留 `REAndroid/APKEditor` 重打包工具特征。
  2. 真机实测运行阶段，应用在桌面启动后直接拉起系统运行时权限弹窗，以 `Chrome` 名义向用户请求拨打和管理电话权限（`"Allow Chrome to make and manage phone calls?"`，提供 `Allow` 与 `Deny` 按钮），同时在 Manifest 中声明了电池优化白名单、包列表查询及短信收发等 30 项权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段应用内自绘诱骗文案（真机首屏实测直接触发以冒名品牌 `Chrome` 呈现的系统通话权限请求弹窗）。

![阶段 1 实景（本样本真机实采）：SHA-256 前缀 3eb051e277e7 启动后在 Android 桌面弹出“Allow Chrome to make and manage phone calls?”系统权限请求框](../../assets/samples/android/3eb051e277e7_emu_step1.png)

#### 阶段 2：后台驻留与目标网银切前台监测

* **行为序列与强迫交互**：
  1. 样本声明 `FOREGROUND_SERVICE` 与 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 以维持后台保活，并借助 `QUERY_ALL_PACKAGES` 探测设备上的银行、支付与贷款类应用。
  2. 与同类 `Coper` 样本（`b61b36bfd72e`）一致，该样本在静态 `AndroidManifest.xml` 中未显式注册无障碍服务及 XML 配置文件（`是否注册无障碍服务/权限: False`），主要依靠组件 `com.nameown12.*`（含 `LogSrv` 等服务）与内嵌 11 份 WebView HTML/JS 资产协同支撑后续注入逻辑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：触发全屏 WebView 登录覆盖层窃取账密

* **行为序列与强迫交互**：
  1. 样本内置 WebView 资产（11 份 HTML/JS 文件），并在字符串层面命中 `accessibility`、`update`、`password`、`pin`、`cvv`、`otp`、`seed`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`loan`、`credit` 等关键诱骗词汇。
  2. 按 Coper / Octo 家族既定机制，当监测到目标网银或金融应用进入前台时，恶意程序随即将全屏仿冒登录 WebView 覆盖层压栈至原应用之上，诱骗受害者以为会话超时或需要重新验证而输入登录口令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档摘要记载该行为序列采用移动网银账户登录与会话超时重登核验话术，通过全屏 WebView 动态覆盖层套取受害者登录凭据。

![阶段 3 实景（同行为序列通用 WebView 登录覆盖层参照）：仿冒登录页显示“Hey, Login Now”标题、输入栏、“Next”按钮与“Forgot password?”链接的多帧交互态](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 4：串联卡密核验页与短信拦截完成资金收割

* **行为序列与强迫交互**：
  1. 在登录凭据回传后，同类移动网银覆盖层木马会进一步渲染银行卡详情/CVV 核验覆盖层（本样本命中 `cvv`、`bank`、`loan`、`credit`、`seed` 关键词），收集卡号与安全码。
  2. 同时利用已获批的 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS` 与 `CALL_PHONE` 权限拦截银行短信动态口令（OTP）并屏蔽/操控通知，使攻击者得以绕过二次验证完成盗刷或贷款欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（同行为序列二阶段卡密核验 WebView 覆盖层参照）：仿制银行卡信息填写页显示“Enter card details”、卡组织图标、“Card number”输入框与“Continue”按钮](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **包结构与重打包特征**：
  * 基础元数据：`ChromeG++ncelleme.apk`，应用名 `Chrome`，包名 `homeworkout.homewosrkouts.noequipment`，`minSdk=26` / `targetSdk=28`，非 Flutter（`libapp.so=False`）、非 UniApp（`UniApp=False`），内置 WebView 资产 11 份，未发现商用加壳特征。
  * 外联 URL 中包含 `https://github.com/REAndroid/APKEditor`，反映样本制作或二次打包过程中使用了 APK 反编译/重打包工具链，且残留有 Snapkit 与 Klarna Mobile SDK 外部引用地址（疑为宿主任意应用/混合包体原有依赖）。
* **核心组件拓扑（混淆命名类）**：
  * Activities（前 12 个提取项）：`com.nameown12.p045l`、`com.nameown12.p078y`、`com.nameown12.p062m`、`com.nameown12.p041j`、`com.nameown12.p030x`、`com.nameown12.tzmjlgjfdqhfc`、`com.nameown12.p075m`、`com.nameown12.p090h`、`com.nameown12.p062p`、`com.nameown12.zreuctkootj`、`com.nameown12.ycpsttrsga`、`com.nameown12.p086v`
  * Services（前 10 个提取项）：`com.nameown12.smbwxmumbvl`、`com.nameown12.p064g`、`com.nameown12.p020g`、`com.nameown12.cwdgimnuifj`、`com.nameown12.LogSrv`、`com.nameown12.p093e`、`com.nameown12.p032n`、`com.nameown12.gxmctqsouzqgleg`、`com.nameown12.fiinbmvxzhkuik`、`com.nameown12.vjqrcymgvl`
* **提取的外联 URL 与敏感关键词**：
  * 过滤系统命名空间后的外联 URL（前 10 条）：
    * `https://accounts.snapchat.com`
    * `https://accounts.snapchat.com/accounts`
    * `https://api.snapkit.com`
    * `https://docs.google.com/viewer?url=`
    * `https://github.com/REAndroid/APKEditor`
    * `https://us-central1-gcp.api.snapchat.com`
    * `https://x.klarnacdn.net/mobile-sdk/klarna-mobile-sdk-payments-wrapper-v2/v1/index.html`
    * `https://x.klarnacdn.net/mobile-sdk/mobile-js-snippet/v1/app.min.js`
    * `https://x.klarnacdn.net/mobile-sdk/sdk-client-configuration/v2/configuration/config.json`
    * `https://x.klarnacdn.net/mobile-sdk/wrapper-init-script/v1/script/WrapperInitScript.js`
  * 诱骗语义关键词命中：`accessibility`、`update`、`password`、`pin`、`cvv`、`otp`、`seed`、`install`、`overlay`、`chrome`、`security`、`verify`、`bank`、`loan`、`credit`。未检出 TRC-20 地址。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04）](https://bazaar.abuse.ch/sample/3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04/)
* **真实下载样本**：
  * MalwareBazaar 链接：[https://bazaar.abuse.ch/sample/3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04/](https://bazaar.abuse.ch/sample/3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04/)
  * 完整 SHA-256：`3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_3eb051e277e7_3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_3eb051e277e74d61.apk`（原归档目录：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3eb051e277e74d61\3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.apk` 与 `c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\3eb051e277e74d6154a47ae259e3606a35fcc4638bd219f43293090b74c27a04.zip`）
