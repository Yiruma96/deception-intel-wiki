# [sample] Ermac 伪装流媒体应用与 NPManager 加壳窃密投递样本（`com.jakedegivuwuwe.yewo` / `d0279f6a`）

* **攻击类型**：其他用户行为诱骗（静默窃密与投递） · 伪装热门流媒体应用、NPManager 重打包加壳与多高危权限窃密 Android 木马
* **活跃时间与地区**：2025 年 6 月 25 日（MalwareBazaar 首次捕获时间 `2025-06-25 09:14:16`） · 面向流媒体观看人群（伪装应用名为 `InatBOX` / `inatboxtv15.apk`） · 样本文件大小 `1,067,277` 字节，声明 `27` 项系统权限
* **涉事软件与样本**：
  * **恶意家族**：`Ermac`
  * **样本元数据**：伪装应用名 `InatBOX`，原始文件名 `inatboxtv15.apk`，包名 `com.jakedegivuwuwe.yewo`，`minSdk=26` / `targetSdk=30`，签名证书为 `META-INF/APKEASYT.RSA`（NPManager 第三方重打包与加壳特征），SHA-256 `d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792`
  * **高危权限（共 27 项，含 10 项核心高危权限及清单声明）**：`android.permission.CALL_PHONE`、`android.permission.FOREGROUND_SERVICE`、`android.permission.QUERY_ALL_PACKAGES`、`android.permission.READ_CONTACTS`、`android.permission.READ_SMS`、`android.permission.RECEIVE_SMS`、`android.permission.REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`android.permission.REQUEST_INSTALL_PACKAGES`、`android.permission.SEND_SMS`、`android.permission.SYSTEM_ALERT_WINDOW`；底层清单扫描亦检出 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService` 与 `BIND_DEVICE_ADMIN` 声明
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Ermac_d0279f6afa15_d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Ermac_d0279f6afa15e292.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热门流媒体应用伪装与第三方重打包投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷伪装为流媒体客户端 `InatBOX`（`inatboxtv15.apk`），包名随机化构造为 `com.jakedegivuwuwe.yewo`，以吸引用户侧载安装。
  2. 样本使用 `META-INF/APKEASYT.RSA` 签名并结合 `npmanager`（NPManager）进行重打包与加壳处理，规避常规静态特征检测。
  3. 应用未内置 Flutter `libapp.so`、UniApp 框架或本地 HTML/WebView 覆盖层资源。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：端内多维高危权限申请与后台持久化

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中合计声明 27 项权限，在端内申请 `SYSTEM_ALERT_WINDOW`（悬浮窗）、`REQUEST_INSTALL_PACKAGES`（安装未知应用，用于二次投递载荷）以及 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` 与 `FOREGROUND_SERVICE`（前台服务保活）。
  2. 底层清单扫描同步检出 `BIND_ACCESSIBILITY_SERVICE`、`AccessibilityService` 与 `BIND_DEVICE_ADMIN` 权限及服务声明（常规元数据提取未识别出独立无障碍 XML 配置文件），使样本在运行期具备无障碍交互、悬浮窗覆盖与设备管理员驻留的能力基础。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：通信数据窃取、设备探测与静默投递边界

* **行为序列与强迫交互**：
  1. 样本声明 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS`、`CALL_PHONE` 与 `QUERY_ALL_PACKAGES`，可读取联系人、收发并拦截短信（含一次性验证码）、发起电话呼叫及枚举已安装应用列表。
  2. 字符串扫描命中 `accessibility`、`pin`、`overlay`、`chrome` 等关键词；但由于样本经 `npmanager` 加壳保护，且本地未包含 HTML 页面或密码框静态资产，完整 DEX 执行逻辑与外联 C2 域名在静态层面未直接暴露（无明文 URL 与 TRC-20 地址），需结合动态解密或真机运行时观测确认。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **打包与签名对抗**：APK 体积为 `1,067,277` 字节，仅包含 1 个 `classes.dex`；签名文件为 `META-INF/APKEASYT.RSA`，加壳指纹命中 `npmanager`，导致常规静态反编译无法直接解出完整 DEX 业务代码与明文 C2 URL。
* **本地静态资源边界**：Flutter `libapp.so`=`False`、UniApp=`False`、内置 WebView/HTML 资产为空，未见本地预置银行覆盖层或假密码框页面。
* **核心组件拓扑（混淆包名路径）**：
  * **Activities（前 8 个）**：`com.cisojemopatude.yazi.catozotu.serezupifurizu`、`com.cisojemopatude.yazi.catozotu.safotehehefu`、`com.cisojemopatude.yazi.xubetakuzolesa.taze`、`com.cisojemopatude.yazi.catozotu.zafewo`、`com.cisojemopatude.yazi.hisuli`、`com.cisojemopatude.yazi.catozotu.salahezimuyi`、`com.jakedegivuwuwe.yewo.nepesi`、`com.cisojemopatude.yazi.cuzeteyore.zarebisexakulo`。
  * **Services（前 6 个）**：`com.cisojemopatude.yazi.nopofoyuwure.pozetinawo`、`com.cisojemopatude.yazi.nopofoyuwure.hefawijekirumoga`、`com.cisojemopatude.yazi.xubetakuzolesa.jexibapupi`、`com.cisojemopatude.yazi.nopofoyuwure.kozoxirohizuge`、`com.cisojemopatude.yazi.nopofoyuwure.nagodehevazuyi`、`com.cisojemopatude.yazi.nopofoyuwure.kibo`。
* **语义关键词命中**：`accessibility`、`pin`、`overlay`、`chrome`；未检出明文外联 URL 及 TRC-20 地址。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792）](https://bazaar.abuse.ch/sample/d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792)
* **真实下载样本**：
  * **MalwareBazaar 链接**：[https://bazaar.abuse.ch/sample/d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792/](https://bazaar.abuse.ch/sample/d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792)
  * **完整 SHA-256**：`d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Ermac_d0279f6afa15_d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Ermac_d0279f6afa15e292.apk`
  * **关联归档文件**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\d0279f6afa15e292\d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.apk`；`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\d0279f6afa15e292\d0279f6afa15e29234f752229e9b91312fc118f1c73971a2042e163d586c3792.zip`（归档解压密码 `infected`）
