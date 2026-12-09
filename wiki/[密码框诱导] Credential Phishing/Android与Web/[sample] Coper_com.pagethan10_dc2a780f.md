# [sample] Coper / com.pagethan10 伪装 Google Chrome 索取通讯录与短信权限并内置 WebView 覆盖层样本（dc2a780f）

* **攻击类型**：密码框诱导 / 高危权限诱导（Android `Coper / FakeChrome / Octo` 家族已签名银行木马，伪装 `Google Chrome` 索取通讯录/短信/通话高敏权限并内置 WebView 覆盖层资产）
* **活跃时间与地区**：首次捕获 `2026-02-28 21:10:40`（实测分析日期 `2026-12-03`）· 在野 Android 样本（原文未披露具体国家/省市分布与发案总量）
* **涉事软件与样本**：投递文件名 `Chrome.apk`；应用显示名 `Google Chrome`；包名 `com.pagethan10`；归属家族 `Coper / Octo`（标签 `apk, coper, FakeChrome, Octo, signed`）；APK 体积 `2,938,129` B（1 个未加壳 DEX，`minSdk=23` / `targetSdk=33`，内嵌 7 份 HTML/JS WebView 资产）；高危权限共 31 项（含 `CALL_PHONE`、`FOREGROUND_SERVICE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SEND_SMS`）；核心组件含 `com.pagethan10.p013h` 等混淆 Activities 及 `com.pagethan10.p068s` 等 Services；SHA-256 `dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_dc2a780f6abb_dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_dc2a780f6abb9f0e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 `Google Chrome` 启动与系统高敏权限申请

* **行为序列与强迫交互**：
  1. 样本以 `Chrome.apk` 投递并以自签/重签证书签名（`signed`），安装后冒充 `Google Chrome` 浏览器图标潜伏于应用抽屉。
  2. 在真机 UTG 实测跑测中（共 8 帧、0 截断），常规启动未立即弹出界面，随后通过内部组件 `com.pagethan10.p064x` 与 `.p010r` 静态 Activity 跳转探针触发系统授权界面 `GrantPermissionsActivity`，向受害者索取访问通讯录权限（`READ_CONTACTS`）；同时清单内声明了 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`CALL_PHONE` 与 `QUERY_ALL_PACKAGES` 等共计 31 项权限，为后续拦截短信验证码、枚举银行应用及呼转控制铺路。
* **真实诱骗原话 / 界面文案**：

> **【系统高敏权限授权弹窗（本样本真机 UTG 实采）】**
> * 权限确认文案：`"Allow Google Chrome to access your contacts?"`（“允许 Google Chrome 访问您的通讯录吗？”）
> * 按钮选项：`"Allow"`（“允许”）、`"Deny"`（“拒绝”）

![阶段 1 实景（本样本真机 UTG 实采）：8 帧轨迹记录仿冒 Google Chrome 在桌面抽屉与授权页之间跳转并拉起访问通讯录系统权限弹窗](../../assets/samples/android/dc2a780f6abb_utg_storyboard.png)

#### 阶段 2：前台银行应用监听与 WebView 登录覆盖层窃密（同序列机制参照）

* **行为序列与强迫交互**：
  1. 样本静态包内预置了 7 份 HTML/JS WebView 资产，DEX 字符串命中 `accessibility`、`password`、`pin`、`cvv`、`chrome`、`security`、`update`、`install` 等典型诱骗关键词。
  2. 当后台混淆服务（如 `com.pagethan10.p068s`、`com.pagethan10.p084x` 等）配合 C2 策略运行时，木马即在目标应用前台切出全屏高仿 WebView 登录表单，诱导用户输入账号与登录口令（静态未提取到独立 C2 域名，以下为同序列 WebView 登录覆盖层机制参照）。
* **真实诱骗原话 / 界面文案**：

> **【WebView 覆盖层登录表单文案（同序列机制参照）】**
> * 表单标题：`"Hey, Login Now"`（“嘿，立即登录”）
> * 输入框占位符：`"Employee ID"`（“员工 ID” / 账号框）
> * 提交与辅助按钮：`"Next"`（“下一步”）、`"Forgot password?"`（“忘记密码？”）

![阶段 2 实景（同序列机制参照）：WebView 覆盖层在目标应用前台渲染全屏账号密码表单窃取登录凭据](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

#### 阶段 3：二阶段银行卡号与 CVV 绑卡重验（同序列机制参照）

* **行为序列与强迫交互**：
  1. 结合静态命中的 `cvv`、`pin` 关键词，同类覆盖层木马在获取登录口令后常继发弹出二阶段银行卡信息核验页面，诱导受害者填报银行卡号与 CVV 安全码，再配合拦截的短信验证码（`RECEIVE_SMS` / `READ_SMS`）实施资金盗刷。
* **真实诱骗原话 / 界面文案**：

> **【二阶段银行卡信息核验覆盖层文案（同序列机制参照）】**
> * 页面标题：`"Enter card details"`（“输入银行卡详细信息”）
> * 卡组织徽标：American Express、VISA、MasterCard、Diners Club、Discover、JCB
> * 输入框占位符：`"Card number"`（“银行卡号”）
> * 提交按钮：`"Continue"`（“继续”）

![阶段 3 实景（同序列机制参照）：仿制银行卡信息填写覆盖层页面诱导输入卡号与支付校验信息](../../assets/samples/android/51f9c37c3eec_apk_webview_overlay.png)

---

### 真实样本静态逆向与代码对抗特征

* **包体结构与重打包工具痕迹**：
  * APK 体积 `2,938,129` B（约 2.8 MB），含 1 个未加壳 DEX 文件，无商用加壳特征；`minSdk=23`、`targetSdk=33`，内置 HTML/JS 资产 7 份。
  * 静态提取 URL 中出现 `https://github.com/REAndroid/APKEditor` 及 UnityAds SDK 接口，提示样本可能利用 `APKEditor` 在合法应用或广告 SDK 壳体基础上重打包/注入生成。
* **混淆组件拓扑（`com.pagethan10`）**：
  * **Activities（前 11 个）**：`com.pagethan10.p013h`、`com.pagethan10.p051l`、`com.pagethan10.p084c`、`com.pagethan10.p024i`、`com.pagethan10.p078w`、`com.pagethan10.p019x`、`com.pagethan10.p071u`、`com.pagethan10.p020f`、`com.pagethan10.p061e`、`com.pagethan10.p063j`、`com.pagethan10.p054i`。
  * **Services（前 10 个）**：`com.pagethan10.p068s`、`com.pagethan10.p084x`、`com.pagethan10.p061l`、`com.pagethan10.p066j`、`com.pagethan10.p062m`、`com.pagethan10.p052j`、`com.pagethan10.p060a`、`com.pagethan10.p070a`、`com.pagethan10.p081c`、`com.pagethan10.p041x`。
* **权限、关键词与静态外联提取**：
  * **高危权限（共 31 项中的关键项）**：`android.permission.CALL_PHONE`、`android.permission.FOREGROUND_SERVICE`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.READ_CONTACTS`、`android.permission.READ_SMS`、`android.permission.RECEIVE_SMS`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.SEND_SMS`（未静态注册无障碍 XML 配置）。
  * **诱骗语义关键词命中**：`accessibility`、`update`、`password`、`pin`、`cvv`、`install`、`chrome`、`security`。
  * **静态提取到的内置/第三方 URL**：`http://gateway.unityads.unity3d.com/v1`、`https://gateway.unityads.unity3d.com/v1`、`https://github.com/REAndroid/APKEditor`、`https://scar.unityads.unity3d.com/v1/capture-scar-signals`（属集成 SDK 与重打包工具引用，真正 C2 地址未明文暴露）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（dc2a780f6abb）](https://bazaar.abuse.ch/sample/dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8)
* **样本静态提取的外联与第三方引用 URL**：
  * [http://gateway.unityads.unity3d.com/v1](http://gateway.unityads.unity3d.com/v1)
  * [https://gateway.unityads.unity3d.com/v1](https://gateway.unityads.unity3d.com/v1)
  * [https://github.com/REAndroid/APKEditor](https://github.com/REAndroid/APKEditor)
  * [https://scar.unityads.unity3d.com/v1/capture-scar-signals](https://scar.unityads.unity3d.com/v1/capture-scar-signals)
* **真实下载样本**：
  * SHA-256：`dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8`
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/Coper_dc2a780f6abb_dc2a780f6abb9f0ec0a6675f20acb91ebe2a8748297682a59daf9164fbea2ee8.zip`
  * 本地样本总库载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/Coper_dc2a780f6abb9f0e.apk`
