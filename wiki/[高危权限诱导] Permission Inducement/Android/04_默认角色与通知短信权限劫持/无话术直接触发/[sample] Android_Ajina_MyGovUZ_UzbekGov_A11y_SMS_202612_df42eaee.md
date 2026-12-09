# [sample] 2026年12月 Ajina 仿乌兹别克政务门户 MyGov.uz 无障碍与短信劫持实样（df42eaee）

* **攻击类型**：Android 银行与窃密木马 / 政务门户仿冒与无障碍服务滥用
* **活跃时间与地区**：2026-12-06 实时在野捕获（MalwareBazaar，与同家族相册诱饵样本 `816b10d7` 同日捕获）；面向乌兹别克斯坦及中亚地区用户，感染量与涉案金额原文未披露。
* **涉事软件与样本**：
  * **恶意家族**：`Ajina`
  * **仿冒平台与交付文件名**：仿冒乌兹别克斯坦国家级政务服务门户 `MyGov.uz`；原始交付文件名 `YagonaPortalMyGov_AjinaBanker_df42eaeee459.apk`
  * **包名与目标版本**：`org.zzzz.aaa`（随机占位包名；`targetSdk=34`）
  * **签名证书**：原档案记载由泄露的 AOSP 测试密钥（`android@android.com`）签发
  * **高危权限与无障碍组件**：`AndroidManifest.xml` 实测声明 18 项权限（核心精简权限含 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`CALL_PHONE` 等），声明完整无障碍服务 `AccessibilityService` / `BIND_ACCESSIBILITY_SERVICE`，并包含 `MediaProjection`
  * **文件体积与哈希**：APK 体积 `2,110,492` 字节（含单个未加壳 `classes.dex`，共 `1,428,272` 字节）；SHA-256 `df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Ajina_df42eaeee459_df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ajina_df42eaeee4594820.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒政务补贴与税务核验通知诱导下载

* **行为序列与强迫交互**：
  1. 攻击者冒用乌兹别克斯坦国家级政务服务门户 `MyGov.uz` 名义，以政务补贴申领或税务核验通知为诱饵诱导用户下载恶意安装包 `YagonaPortalMyGov_AjinaBanker_df42eaeee459.apk`（`2,110,492` 字节）。
  2. 样本内部采用毫无关联的随机占位包名 `org.zzzz.aaa`，面向 `targetSdk=34` 构建。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 冒用乌兹别克斯坦国家级政务服务门户 `MyGov.uz` 权威名义，以政务补贴申领或税务核验通知为由诱导受害者下载并侧载安装假冒政务应用。

#### 阶段 2：运行时通话权限申请与无障碍短信服务引导

* **行为序列与强迫交互**：
  1. 侧载启动后，应用首先弹出系统运行时权限请求框，要求授予 `MyGov.uz` 拨打和管理通话等基础高敏权限。
  2. 随后，木马以“政务安全验证”话术引导受害者进入系统设置，开启经过资源伪装的无障碍服务 `Accessibility SMS Service` 及来电筛选服务。
* **真实诱骗原话 / 界面文案**：

> **【Android 系统运行时权限弹窗文案（本机实拍实景）】**
> * `"Allow MyGov.uz to make and manage phone calls?"`（是否允许 MyGov.uz 拨打和管理通话？，选项：`Allow` / `Deny`）
>
> **【应用内资源伪装的无障碍及来电服务文案】**
> * `"Accessibility SMS Service"`（无障碍短信服务）
> * `"Screening an incoming call"`（来电筛选）

![阶段 2 实景（本机实拍）：纯黑背景上弹出系统权限弹窗“Allow MyGov.uz to make and manage phone calls?”，下方含 Allow 与 Deny 按钮](../../../../assets/samples/android/df42eaeee459_emu_step1.png)

#### 阶段 3：无障碍屏幕读取、短信劫持与银行风控来电屏蔽

* **行为序列与强迫交互**：
  1. 取得无障碍服务授权后，木马调用无障碍节点检索与全局操作原语在后台自动交互并持续读取屏幕内容。
  2. 结合 `READ_SMS`、`RECEIVE_SMS` 与 `MediaProjection` 能力实时截取银行一次性验证码短信及屏幕敏感信息，同时利用来电拦截服务屏蔽银行风控回访电话，并配合锁屏状态监测（`keyguard_pin_check`）实施账户窃密。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **清单权限与无障碍声明**：标准未加壳 APK，含单个 `classes.dex`（`1,428,272` 字节）。`AndroidManifest.xml` 实测声明 18 项权限（含 `READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS` 等）及完整的 `AccessibilityService` / `BIND_ACCESSIBILITY_SERVICE` 组件声明；`targetSdk=34`，占位包名 `org.zzzz.aaa` 与官方 `MyGov.uz` 存在明显冲突。
* **无障碍与锁屏核心原语**：DEX 字节明文命中 `AccessibilityNodeInfo`、`AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`MediaProjection` 以及 `a11y_find_by_id`、`a11y_find_by_text`、`a11y_global_action`、`a11y_window_content`、`keyguard_pin_check` 五类核心原语。
* **MT Manager 资源混淆与签名复用**：ARSC 资源键名被 MT Manager 混淆替换为 `MT_Bin jRP__al_aWr `（映射值 `Accessibility SMS Service`）与 `MT_Bin RnOAU `（映射值 `Screening an incoming call`）；签名证书沿用泄露的 AOSP 测试密钥（`android@android.com`），与同日捕获的同家族相册诱饵样本（`816b10d7`）具有同源打包链路特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于本地落盘实样静态逆向与动态观测的独立样本档案，无外部独立网页报告。
* **真实下载样本**：
  * MalwareBazaar 在野样本归档（首次捕获：`2026-12-06`），SHA-256：`df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7`
  * 本地解包样本：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Ajina_df42eaeee4594820.apk`
  * 本地加密归档包：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Ajina_df42eaeee459_df42eaeee45948203ce98de827d05374645f220adc63e1c9854d3fe2b603d6c7.zip`
