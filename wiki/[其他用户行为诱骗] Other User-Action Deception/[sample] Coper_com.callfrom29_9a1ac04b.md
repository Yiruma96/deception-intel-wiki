# [sample] Coper / Octo 银行木马伪装 Google Chrome 照片诱饵侧载样本（com.callfrom29 · 9a1ac04b）

* **攻击类型**：Android 银行木马与远程控制载荷 · 伪装照片附件侧载投递 + 仿冒系统浏览器隐藏式多权限窃密
* **活跃时间与地区**：2026-02-03 06:56:36（MalwareBazaar 首次捕获） · 涉及地区、发案数量、实际感染量与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：伪装应用名 `Google Chrome` · 原始投递文件名 `faaa4dd_foto_9W`（1,176,811 字节） · 包名 `com.callfrom29` · 目标版本 `minSdk=23` / `targetSdk=33` · 恶意家族 `Coper` · 双重伪造签名证书：v1 `META-INF/ANDROIDD.RSA`（`CN=Android Debug, OU=Android, O=Unknown, C=US`，有效期 `2013-12-31` 至 `2052-04-30`）与 APK Signature Scheme v2/v3 区块（`CN=np` 南京 NP Manager 默认签名，有效期 `2021-04-25` 至 `2030-08-26`） · 原生加载库 `libVWtcPbPQU.so`（四 ABI：`armeabi-v7a`、`arm64-v8a`、`x86`、`x86_64`）与内置加密载荷 `res/kg`（1,039,272 字节） · 声明高危权限共 39 项，含 `BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`（`USES_POLICY_FORCE_LOCK`）、`BIND_NOTIFICATION_LISTENER_SERVICE`、`FOREGROUND_SERVICE_MEDIA_PROJECTION`、`ACCESS_NOTIFICATION_POLICY`、`USE_FULL_SCREEN_INTENT`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`READ_CONTACTS`、`WRITE_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS`、`REQUEST_DELETE_PACKAGES`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`SCHEDULE_EXACT_ALARM`、`USE_EXACT_ALARM` 等 · 未直接提取到明文 C2 URL 或 TRC-20 地址 · SHA-256：`9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Coper_9a1ac04b85cc_9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Coper_9a1ac04b85cc6f35.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以“照片”命名伪装与系统浏览器身份进行侧载投递

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK 投递文件命名为 `faaa4dd_foto_9W`（以常见图片/照片词缀 `foto` 降低收件人或社交渠道接收时的戒心），诱导受害者在 Android 设备上下载并侧载安装。
  2. 安装后，应用在系统内将显示名称伪装为 `Google Chrome`（包名为随机生成风格 `com.callfrom29`），混入系统常见应用列表中掩盖真实身份。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：安装后壳层释放与端内多组件界面诱导

* **行为序列与强迫交互**：
  1. 启动后由四架构原生库 `libVWtcPbPQU.so` 与 `classes.dex`（8,628 字节）在运行时解密释放 `res/kg` 中封装的二阶段核心载荷（1,039,272 字节）。
  2. 样本内置 `com.callfrom29.NotificationPermAct`、`com.callfrom29.WebViewActivity` 及基于 `res/R5.xml`、`res/m6.xml`、`res/x1.xml` 布局的弹窗、复选框引导界面与 WebView 页面，用于在端内引导用户完成通知权限、电池优化白名单及相关系统特权确认。
  3. 样本未在静态明文资源或未解密层中暴露具体多语言 HTML 覆盖页或密码输入框文案。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（布局文件 `res/m6.xml` 仅含通用占位文本 `Dialog Title`、`Dialog message goes here` 与 `Cancel`）。

#### 阶段 3：无障碍、设备管理器与通知监听等多项高危权限连环获取

* **行为序列与强迫交互**：
  1. 清单内同步声明 `AccessibilityService`（配置 `res/ln.xml`，包含 `canRetrieveWindowContent` 与 `canPerformGestures`）、`DeviceAdminReceiver`（配置 `res/jK.xml`，包含 `force-lock`、`wipe-data`、`reset-password`、`watch-login` 等策略）及 `NotificationListenerService`。
  2. 结合 `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`ACCESS_NOTIFICATION_POLICY` 与 `MODIFY_AUDIO_SETTINGS`，实现后台保活与静音勿扰控制，防止敏感短信或操作提示引起受害者警觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：录屏监控、短信拦截与远程劫持收割（清单宣告能力）

* **行为序列与强迫交互**：
  1. 样本声明 `FOREGROUND_SERVICE_MEDIA_PROJECTION` 与 `USE_FULL_SCREEN_INTENT`、`REORDER_TASKS`，具备在高版本 Android 系统上发起实时屏幕录制、锁屏抢占与后台窗口调度的能力。
  2. 同时声明 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS`、`CALL_PHONE`、`READ_CONTACTS`、`QUERY_ALL_PACKAGES` 等权限，可支撑金融类应用识别、短信验证码拦截、外呼/短信转发及设备锁定等银行木马典型收割操作（注：因核心业务载荷加密存放于 `res/kg` 且依赖 `libVWtcPbPQU.so` 运行期解密，具体运行时交互弹窗与 C2 通信指令需动态脱壳后进一步提取）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 压缩方法字段篡改对抗（反静态解压）**：
  * 实样共包含 19 个 ZIP 条目，其中 `AndroidManifest.xml`（23,384 字节）实际以未压缩的二进制 AXML 格式（文件头 `03 00 08 00`）存储于归档内，但攻击者刻意篡改了 ZIP 目录与本地头中的 `compress_method` 字段（中央目录记录为 `1968`，本地文件头记录为 `6744`），导致标准 ZIP 解析库与常规静态分析工具在解压阶段直接抛出 `That compression method is not supported` 错误而无法读取权限与组件清单。
* **原生壳层与重打包加密载荷结构**：
  * `classes.dex` 体积仅 8,628 字节，无明文 C2 URL 与明文覆盖层 HTML；核心负载封装于 1,039,272 字节的二进制资源 `res/kg`（首部字节 `10 77 31 e4 44 82 76 53 f9 ea c5 c8 5f 7c 85 c5`），配合四 ABI 同名原生库 `libVWtcPbPQU.so` 实现运行时解密加载：
```text
lib/armeabi-v7a/libVWtcPbPQU.so   (22,616 B)
lib/arm64-v8a/libVWtcPbPQU.so     (18,016 B)
lib/x86/libVWtcPbPQU.so           (16,476 B)
lib/x86_64/libVWtcPbPQU.so        (19,216 B)
res/kg                            (1,039,272 B, encrypted payload)
classes.dex                       (8,628 B, stub loader)
```
* **原始二进制 `AndroidManifest.xml` 与 XML 配置解析实证**：
  * 绕过 ZIP 压缩方法字段后直接解析原始 AXML 与 `res/*.xml` 可确认以下高危组件与权限特征：
```text
Package        : com.callfrom29
App Label      : Google Chrome (stored in resources.arsc)
Key Activities : com.callfrom29.NotificationPermAct, com.callfrom29.WebViewActivity, com.callfrom29.p067n, com.callfrom29.p086h ...
Key Services   : com.callfrom29.BotJobService, AccessibilityService (res/ln.xml), NotificationListenerService
Device Admin   : res/jK.xml (force-lock, wipe-data, reset-password, disable-camera, disable-keyguard-features, watch-login)
Accessibility  : res/ln.xml (canRetrieveWindowContent, canPerformGestures)
Signatures     : v1 META-INF/ANDROIDD.RSA ("Android Debug") + v2/v3 APK Sig Block 42 ("CN=np", 2021-2030)
```
* **静态关键词与布局特征**：
  * 资源布局文件 `res/x1.xml` 声明 `LinearLayout` + `WebView`；`res/R5.xml` 声明带 `CheckBox`、`Button`、`TextView` 的权限引导布局；`res/m6.xml` 声明对话框模板。语义关键词命中 `overlay` 与 `chrome`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar 样本档案（9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d）](https://bazaar.abuse.ch/sample/9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d/)
* **真实下载样本**：
  * MalwareBazaar 归档：[https://bazaar.abuse.ch/sample/9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d/](https://bazaar.abuse.ch/sample/9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d/)
  * SHA-256：`9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Coper_9a1ac04b85cc_9a1ac04b85cc6f35cd83382f258254556a37f1fc314020dbecbde033caa00a8d.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Coper_9a1ac04b85cc6f35.apk`
