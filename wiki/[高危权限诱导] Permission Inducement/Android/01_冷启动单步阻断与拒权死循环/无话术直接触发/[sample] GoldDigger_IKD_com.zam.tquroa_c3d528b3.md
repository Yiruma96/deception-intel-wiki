# [sample] GoldDigger / GoldPickaxe（com.zam.tquroa / c3d528b3）仿冒印尼数字身份证 IKD 诱导无障碍与活体人脸及 PIN 窃密样本逆向剖析

* **攻击类型**：Android 高危权限诱导 · 冒充国家电子政务应用、无障碍提权、3D 人脸活体视频骗录与银行 PIN 覆盖窃密（GoldDigger / GoldPickaxe / GoldFactory 家族）
* **活跃时间与地区**：2025-04-23 16:16:32 在野捕获（MalwareBazaar 来源，`Identitas Kependudukan Digital.apk`）· 针对印度尼西亚公民；单包档案未单独披露感染量与涉案金额
* **涉事软件与样本**：伪装应用名 `Identitas Kependudukan Digital`（印度尼西亚内政部官方数字身份证 IKD，图标采用印尼国徽样式）；包名 `com.zam.tquroa`；`targetSdk=32`（体积 `18,202,026` 字节）；恶意家族 `GoldDigger / GoldPickaxe`（GoldFactory 团伙）；日抛随机 MD5 自签名证书 `CN=Th, OU/O/L/ST=fee476305f1f4372b2fe4a611751ed74, C=50`（签发于 `2025-04-23 02:33:57 UTC`，有效期 1 年）；无障碍服务类 `net.tents.dedrf.service.FocusService`（内部欺骗标识 `auth_name="system_service"`、`directory_resource_id="Android CTS"`）；六大启动与隐身组件含 `SplashActivity`、`NoIconActivty`、`NoIconActivty2`、`NoIconActivty3`、`org.vkjoi.cfuje.AliasTmpActivity`（`label="\u2064"` 不可见字符）及 `org.vkjoi.cfuje.AliasGoogleActivity`；Manifest 声明 37 项权限，包括 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`SYSTEM_OVERLAY_WINDOW`、`GRANT_RUNTIME_PERMISSIONS`、`CAMERA`、`RECORD_AUDIO`、`READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`DISABLE_KEYGUARD`；DEX 采用 `libdpt` 原生加壳并附带 `libASDFGHJ.so`、`libEECIdyNQ.so`、`libVPhLfFBC.so`、`libfZKfZJfW.so` 及腾讯 Matrix 原生库 `libwechatbacktrace.so`、`libtrace-canary.so`；SHA-256 `c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoldDigger_GoldPickaxe_c3d528b3cf8d_c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoldDigger_GoldPickaxe_c3d528b3cf8def72.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充印尼官方电子身份证 IKD 社工投递与安装

* **行为序列与强迫交互**：
  1. 诈骗团伙冒充印度尼西亚人口登记局官员，在 WhatsApp 上联系目标公民，以“完成国家数字身份证年审与激活”为由诱导下载侧载 `Identitas Kependudukan Digital.apk`。
  2. 样本桌面图标采用印尼国徽标志并命名为 `Identitas Kependudukan Digital`（应用抽屉显示 `Identitas ...`），借助官方政务权威背书降低受害者安全警惕。
  3. 应用内部预置 `SplashActivity`、`ActivationActivity`、`CheckPermissionActivity` 与 `TransplentPermissionActivity` 等引导入口，准备在启动后推进权限索取链。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗团伙以人口登记局官员名义在 WhatsApp 要求公民下载 `Identitas Kependudukan Digital.apk` 完成电子身份证年审与激活。

![阶段 1 实景（本机实拍）：真机 UTG 8 帧界面序列显示应用抽屉中的伪装图标 Identitas Kependudukan Digital（带有国徽徽章）及系统尝试拉起 SplashActivity、CheckPermissionActivity 等入口组件的探测状态](../../../../assets/samples/android/c3d528b3cf8d_utg_storyboard.png)

#### 阶段 2：无障碍诱导提权与不可见字符隐身切换

* **行为序列与强迫交互**：
  1. 应用启动后诱导受害者在系统 `Accessibility`（无障碍）列表启用 `net.tents.dedrf.service.FocusService`（服务描述设为 `Identitas Kependudukan Digital`，内部资源标识则冒充 `system_service` 与 `Android CTS`）。
  2. 取得无障碍及辅助点击能力后，样本进一步自动放行相机、麦克风、悬浮窗、读取短信及全包查询等权限。
  3. 获权后样本通过动态切换桌面组件别名至 `NoIconActivty`（1/2/3）或仅含 Unicode 不可见加号 `"\u2064"`（Invisible Plus）的 `org.vkjoi.cfuje.AliasTmpActivity` / `AliasGoogleActivity`，从用户桌面隐藏自身入口图标。
* **真实诱骗原话 / 界面文案**：

> **【内部伪装身份与隐身别名字段】**
> * 无障碍服务描述与内部欺骗标识：`"Identitas Kependudukan Digital"` / `"system_service"` / `"Android CTS"`
> * 桌面隐身组件标签：`"\u2064"`（Unicode Invisible Plus 不可见字符）

![阶段 2 实景（同机制系统界面参照）：以同系列无障碍权限诱导真机 UTG（Protezione Cliente 样本）为参照，展示跳转系统 Accessibility 列表并弹出 Allow ... to have full control of your device?（含 View and control screen / View and perform actions 权限说明）的终态授权框](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：3D 人脸活体视频骗录与中文校验串密码框收割

* **行为序列与强迫交互**：
  1. 在伪造的「身份证实名刷脸核验」环节中，样本调用 `CAMERA` 权限配合人脸方位提示键（`detect_face_left_error`、`detect_face_right_error`、`detect_face_bottom_error`），引导受害者左转头、右转头及低头完成多角度活体人脸录像并回传攻击者；该视频素材将被用于后续深度伪造换脸攻击，以攻破东南亚银行手机客户端的刷脸转账认证。
  2. 在伪造身份认证框或借助无障碍监听与悬浮窗覆盖目标网银界面时，木马诱导受害者输入 6–12 位查询密码与银行 PIN（对应资源键 `error_input_inquire_pwd_content`、`error_input_inquire_pwd_content2` 及 `close_baac_pin_catch_window`）；其中 `account_no_number` 键名直接残留了未删除的简体中文输入校验原文。
* **真实诱骗原话 / 界面文案**：

> **【样本资源字符串泄露的简体中文输入校验原文（`account_no_number`）】**
> * `"请输入6–12位，最少1个字母+数字组合"`

---

### 真实样本静态逆向与代码对抗特征

* **原生加壳与静态可见边界**：APK 含单一 `classes.dex` 并被 `libdpt` 原生壳保护，同时携带 4 个随机命名的原生 `.so` 库（`libASDFGHJ.so`、`libEECIdyNQ.so`、`libVPhLfFBC.so`、`libfZKfZJfW.so`）以及腾讯 Matrix 原生库（`libwechatbacktrace.so`、`libtrace-canary.so`）。由于 DEX 主体经 `libdpt` 加壳，未脱壳的纯 DEX 字节扫描仅能看到少量入口字符串（如 `login`），而 `AndroidManifest.xml` 与资源元数据仍可直接读取。
* **清单权限与六入口隐身矩阵**：Manifest 声明 37 项权限，核心包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`SYSTEM_OVERLAY_WINDOW`、`GRANT_RUNTIME_PERMISSIONS`、`CAMERA`、`RECORD_AUDIO`、`READ_SMS`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES`、`MANAGE_EXTERNAL_STORAGE`、`DISABLE_KEYGUARD`。六大入口组件为：`SplashActivity`、`NoIconActivty`、`NoIconActivty2`、`NoIconActivty3`、`org.vkjoi.cfuje.AliasTmpActivity`（`label="\u2064"`）、`org.vkjoi.cfuje.AliasGoogleActivity`。
* **资源键名与同源团伙指纹**：资源表中记录 95 项带有 `[.yk3]` 后缀（定制 Base64-AES 加密）的业务键名及未加密遗留字段，包含：
  * 活体采集键：`detect_face_bottom_error`、`detect_face_left_error`、`detect_face_right_error`
  * 网银窃密与残留键：`close_baac_pin_catch_window`（残留早期泰国农业银行 BAAC 攻击模块名）、`error_input_inquire_pwd_content`、`error_input_inquire_pwd_content2`、`control_notification_content`、`bus_event_mask_permissionchangeevent`
  * 中文遗留键：`account_no_number = "请输入6–12位，最少1个字母+数字组合"`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为本地样本库单包实测逆向归档；关联父级事件：`[事件] GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷.md`）
* **真实下载样本**：
  * **来源平台**：MalwareBazaar（捕获时间 `2025-04-23 16:16:32`）
  * **SHA-256**：`c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb`
  * **本地样本总库路径**：
    * [GoldDigger_GoldPickaxe_c3d528b3cf8d...zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoldDigger_GoldPickaxe_c3d528b3cf8d_c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.zip)（密码 `infected`）
    * [GoldDigger_GoldPickaxe_c3d528b3cf8def72.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoldDigger_GoldPickaxe_c3d528b3cf8def72.apk)
  * **原始调研归档与真机 UTG 目录**：
    * [c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c3d528b3cf8def72/c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.apk)
    * [c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c3d528b3cf8def7285977649e228dcf01847ce4f1432140cfa9a8067fd302ddb.zip)（密码 `infected`）
    * [GoldDigger__c3d528b3cf](file:///C:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/调研结果/01_实测应用分析/恶意应用/02_跑通有UTG但未触发无障碍/GoldDigger__c3d528b3cf)
