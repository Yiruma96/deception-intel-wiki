# [sample] GoldDigger（com.plofy.aow / c036132c）冒充菲律宾国家电子政务 eGOVph 诱导无障碍与银行 PIN 窃密样本逆向剖析

* **攻击类型**：Android 高危权限诱导 · 冒充国家电子政务门户、无障碍服务滥用、应用枚举与银行 PIN/活体窃密（GoldDigger / GoldFactory 家族）
* **活跃时间与地区**：2025-03-25 在野捕获（MalwareBazaar 来源）· 针对菲律宾（`eGOVph`）并同源关联泰国（BAAC）与印尼（IKD）东南亚跨国政务钓鱼战役；单包档案未单独披露感染量与涉案金额
* **涉事软件与样本**：伪装桌面应用名 `eGOVph`（菲律宾国家电子政务门户）；包名 `com.plofy.aow`；`minSdk=26 -> targetSdk=32`（体积 `17,140,090` 字节）；恶意家族 `GoldDigger / GoldFactory`；无障碍服务类 `org.ogtyj.ololu.service.FocusService`（`description="eGOVph"`）；32 位随机 MD5 自签名证书 `CN=Th, OU/O/L/ST=f2fc6aba7e40437d8f59a5363d89d00b, C=50`；Manifest 声明 33 项权限，包含 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`CAMERA`、`RECORD_AUDIO`、`READ_SMS`、`READ_CONTACTS`、`REQUEST_DELETE_PACKAGES`、`QUERY_ALL_PACKAGES`、`DISABLE_KEYGUARD`、`DUMP`、后台位置权限及国产 ROM 扩展权限 `GET_INSTALLED_APPS`；采用 `libdpt` 原生加壳（`assets/vwwwwwvwww/{arm,arm64,x86,x86_64}/libdpt.so`）及多组混淆 `.so` 库（`libDoShjvnH`、`libUaljhqhi`、`libhSoUyReO`）；SHA-256 `c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoldDigger_c036132c2dbc_c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoldDigger_c036132c2dbcc26a.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充菲律宾国家电子政务门户 eGOVph 侧载落地

* **行为序列与强迫交互**：
  1. 东南亚 GoldFactory 团伙复用此前攻击泰国（BAAC）与印尼（IKD）政务及金融目标的同源架构，将恶意安装包伪装为菲律宾官方电子政务门户 `eGOVph`（包名 `com.plofy.aow`）。
  2. 签名证书采用与印尼 IKD 样本（`c3d528b3`）完全一致的 32 位随机 MD5 串模板（`CN=Th, OU/O/L/ST=..., C=50`），利用政务应用刚需诱骗菲律宾目标用户侧载安装。
* **真实诱骗原话 / 界面文案**：原文未披露安装投递阶段具体社工引流话术。

#### 阶段 2：多页权限诱导与无障碍服务 FocusService 激活

* **行为序列与强迫交互**：
  1. 启动后应用依次引导受害者放行后台运行、悬浮窗（`SYSTEM_ALERT_WINDOW`）及无障碍权限，将无障碍服务 `org.ogtyj.ololu.service.FocusService` 的系统描述伪装为 `eGOVph`。
  2. 诱导受害者进入 Android 系统 `Accessibility`（无障碍）列表定位并开启该服务，随后在拒权场景下通过循环提示窗与通知栏持续施压，迫使完成完全控制授权。
* **真实诱骗原话 / 界面文案**：

> **【系统无障碍列表伪装展示名】**
> * `"eGOVph"`（无障碍服务描述直接冒用菲律宾国家电子政务门户名称）

![阶段 2 实景（同机制系统界面参照）：以同类金融防护无障碍诱导序列（BAWAG PSK Security 样本）为参照，展示后台常驻弹窗、Permission required 诱导提示框、系统 Accessibility 服务列表、顶部 Enable service 通知及拒权后循环重弹同一弹窗的 9 步真机交互流转](../../../../assets/samples/android/21a682236b42_utg_storyboard.png)

![阶段 2 实景（同机制系统界面参照）：以同系列无障碍权限诱导真机 UTG（Protezione Cliente 样本）为参照，展示跳转系统 Accessibility 列表、进入服务详情并弹出 Allow ... to have full control of your device? 终态授权框的流程](../../../../assets/samples/android/0960616a0aeb_utg_storyboard.png)

#### 阶段 3：枚举国产机型金融列表、银行 PIN 覆盖窃密与活体/短信收割

* **行为序列与强迫交互**：
  1. 除常规 `QUERY_ALL_PACKAGES` 外，样本显式申请国产 ROM 扩展权限 `GET_INSTALLED_APPS`，用于在华为、小米、OPPO、vivo 等外销设备中枚举受害者安装的银行与电子钱包清单。
  2. 样本内部资源延续同源团伙架构，保留了来自泰国农业银行（BAAC）版本的窃密窗口标识 `close_baac_pin_catch_window`、权限变更监听事件 `bus_event_mask_permissionchangeevent` 与 80 条加密业务字符串（将 AES 混淆后缀由印尼版的 `[.yk3]` 轮换为 `[.yvb]`），并在 `account_no_number` 键值中泄露简体中文输入校验原文。
  3. 依托 `CAMERA`、`RECORD_AUDIO`、`READ_SMS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`、`DISABLE_KEYGUARD` 与 `REQUEST_DELETE_PACKAGES`，实施银行 PIN 码覆盖捕获、音视频采集、短信拦截与卸载控制。
* **真实诱骗原话 / 界面文案**：

> **【样本资源字符串泄露的简体中文输入校验原文（`account_no_number`）】**
> * `"请输入6–12位，最少1个字母+数字组合"`

---

### 真实样本静态逆向与代码对抗特征

* **`libdpt` 原生加壳与多架构动态库**：APK 体积 `17,140,090` 字节，主 `classes.dex` 采用 `libdpt` 加壳（内置 `assets/vwwwwwvwww/{arm,arm64,x86,x86_64}/libdpt.so`），并附带随机混淆命名的原生 `.so` 库（`libDoShjvnH`、`libUaljhqhi`、`libhSoUyReO`）。因主 DEX 被加壳保护，未脱壳的静态 DEX 扫描仅可见极少明文字符串（如 `login`），而 `AndroidManifest.xml` 与资源键名仍可解析。
* **清单权限与无障碍配置**：`minSdk=26 -> targetSdk=32`，Manifest 声明 33 项权限，明文命中 `BIND_ACCESSIBILITY_SERVICE`、`SYSTEM_ALERT_WINDOW`、`CAMERA`、`RECORD_AUDIO`、`READ_SMS`、`READ_CONTACTS`、`REQUEST_DELETE_PACKAGES`、`QUERY_ALL_PACKAGES`、`DISABLE_KEYGUARD`、`DUMP`、后台位置权限及 `GET_INSTALLED_APPS`。无障碍服务类为 `org.ogtyj.ololu.service.FocusService`（`description="eGOVph"`）。
* **跨国同源指纹**：与 2025-04 印尼 IKD 样本（`c3d528b3`）共享同一套 32 位随机 MD5 证书格式（`CN=Th, C=50`）、`FocusService` 命名规范、`close_baac_pin_catch_window` 与 `bus_event_mask_permissionchangeevent` 键名，以及简体中文 `account_no_number` 校验提示，仅将加密资源后缀从 `[.yk3]` 轮换为 `[.yvb]`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为 MalwareBazaar 在野捕获单包实测逆向归档；关联父级事件：`[事件] GoldDigger仿冒越南政务门户应用诱开无障碍与假客服弹窗盗刷.md`）
* **真实下载样本**：
  * **来源平台**：MalwareBazaar（捕获日期 `2025-03-25`）
  * **SHA-256**：`c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c`
  * **本地样本总库路径**：
    * [GoldDigger_c036132c2dbc...zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/GoldDigger_c036132c2dbc_c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c.zip)（密码 `infected`）
    * [GoldDigger_c036132c2dbcc26a.apk](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/GoldDigger_c036132c2dbcc26a.apk)
  * **原始调研归档路径**：
    * [c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c036132c2dbcc26a/c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c.apk)
    * [c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c036132c2dbcc26afe2691532c84fa8e57bf59181d31b9abe7eaad31f73fa74c.zip)（密码 `infected`）
