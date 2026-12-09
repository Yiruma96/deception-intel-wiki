# [sample] Coper / Octo 银行木马 2026-02 双签伪装与 Android 14+ 录屏权限样本（com.lessfire68 · 73aef1d8）

* **攻击类型**：Android 银行木马与远程控制载荷 · 伪装照片附件侧载投递 + 双重公开调试/打包器证书签名 + 高版本实时录屏与无障碍远控窃密
* **活跃时间与地区**：2026-02-03 06:56:37（MalwareBazaar 首次捕获） · 涉及地区、发案数量、实际感染量与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：伪装应用名 `Google Chrome` · 原始投递文件名 `fbcb539_foto_9W`（1,176,795 字节） · 包名 `com.lessfire68` · 目标版本 `minSdk=23` / `targetSdk=33` · 恶意家族 `Coper / Octo` · 双重伪造签名证书：v1 `META-INF/ANDROIDD.RSA`（`CN=Android Debug, OU=Android, O=Unknown, C=US`，SHA-1 前缀 `FA:C6:17:45...`，有效期 `2013-12-31` 至 `2052-04-30`）与 APK Signature Scheme v2/v3 区块（`CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国`，SHA-1 前缀 `49:26:82:F8...`，有效期 `2021-04-25` 至 `3020-08-26`） · 原生加载库 `libgMepE.so`（四 ABI：`armeabi-v7a`、`arm64-v8a`、`x86`、`x86_64`）与加密资源载荷 `res/n2`（1,039,520 字节） · 三大特权服务组件：`AccessibilityService`（`com.lessfire68.p013v`，`@7F090001`）、`DeviceAdminReceiver`（`com.lessfire68.p095a`，`@7F090000`）、`NotificationListenerService`（`com.lessfire68.p023y`） · 声明 38 项关键权限，含 `FOREGROUND_SERVICE_MEDIA_PROJECTION`、`USE_FULL_SCREEN_INTENT`、`ACCESS_NOTIFICATION_POLICY`、`MODIFY_AUDIO_SETTINGS`、`USES_POLICY_FORCE_LOCK`、`REORDER_TASKS`、`BROADCAST_SMS`、`RECEIVE_WAP_PUSH`、`READ_SMS`、`SEND_SMS`、`USE_EXACT_ALARM`、`SCHEDULE_EXACT_ALARM`、`USE_FINGERPRINT` 等 · 未直接提取到明文 C2 域名或 URL · SHA-256：`73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Coper_73aef1d852c9_73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Coper_73aef1d852c9c400.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以“照片”文件诱饵投递并伪装为系统浏览器

* **行为序列与强迫交互**：
  1. 攻击者将恶意 APK 投递文件命名为 `fbcb539_foto_9W`（以“照片”相关文件名通过社交渠道或落地页诱骗受害者下载侧载）。
  2. 应用安装后将显示名称伪装为 `Google Chrome`（实际包名为 `com.lessfire68`），且在常规启动声明中隐藏常规桌面入口特征，降低受害者事后排查与卸载概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：原生壳层释放载荷与端内权限引导界面呈现

* **行为序列与强迫交互**：
  1. 应用启动后，由四 ABI 原生库 `libgMepE.so` 配合 `classes.dex`（8,632 字节）在内存或本地动态解密释放 `res/n2` 中存放的二阶段载荷（1,039,520 字节）。
  2. 样本内声明 `com.lessfire68.NotificationPermAct`、`com.lessfire68.WebViewActivity` 及基于 `res/R5.xml`、`res/m6.xml`、`res/x1.xml` 的弹窗/复选框确认与 WebView 页面，用于在端内引导用户完成通知授权与后续权限授予。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（静态布局 `res/m6.xml` 仅保留通用占位文案 `Dialog Title`、`Dialog message goes here` 与 `Cancel`）。

#### 阶段 3：无障碍服务、设备管理器与通知监听三权连环获取

* **行为序列与强迫交互**：
  1. 通过伪装 `Google Chrome` 的辅助引导流程，诱导受害者依次开启无障碍服务 `com.lessfire68.p013v`（配置 `res/Wc.xml`，声明 `canRetrieveWindowContent` 与 `canPerformGestures`）、激活设备管理器 `com.lessfire68.p095a`（配置 `res/FR.xml`，含强制锁屏、密码重置与擦除策略）并授权通知监听服务 `com.lessfire68.p023y`。
  2. 借助 `ACCESS_NOTIFICATION_POLICY` 与 `MODIFY_AUDIO_SETTINGS` 将设备切换为静音或勿扰状态，屏蔽系统通知音及安全警示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：高版本实时录屏 VNC 接管与短信/锁屏盗刷（清单宣告能力）

* **行为序列与强迫交互**：
  1. 样本声明适配 Android 14+ 的 `FOREGROUND_SERVICE_MEDIA_PROJECTION` 权限与 `USE_FULL_SCREEN_INTENT`、`REORDER_TASKS`，可在获取录屏授权后持续执行高隐蔽性屏幕图像回传（实时 VNC 远控）与全屏抢占。
  2. 同时依托 `READ_SMS`、`SEND_SMS`、`BROADCAST_SMS`、`RECEIVE_WAP_PUSH`、`USE_EXACT_ALARM` 及设备管理器 `USES_POLICY_FORCE_LOCK` 策略，配合无障碍手势执行自动点击、拦截验证码与强制锁屏遮罩，完成远程账户接管与资金转移（注：核心明文行为代码被加密存放于 `res/n2`，运行时完整触发流程需动态脱壳后进一步取证）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ZIP 压缩方法字段篡改（静态解析遮蔽）**：
  * 全包共 19 个 ZIP 条目，`AndroidManifest.xml`（23,496 字节）实际以未压缩二进制 AXML（文件头 `03 00 08 00`）写入，但中央目录中的 `compress_method` 被篡改为 `9552`，本地文件头则被篡改为 `29848`，导致常规 ZIP 解压器与静态解析框架报错 `That compression method is not supported` 并中断读取清单权限。
* **双重黑产默认签名证书实证**：
  * 实样同时携带两套可作为高置信度静态识别锚点的默认测试/打包器签名：
```text
Signature v1 (META-INF/ANDROIDD.RSA) : CN=Android Debug, OU=Android, O=Unknown, C=US (131231223504Z - 20520430223504Z)
Signature v2/v3 (APK Sig Block 42) : CN=np, OU=np, O=np, L=南京, ST=江苏, C=中国 (210425090356Z - 30200826090356Z)
```
* **四 ABI 原生加载器与加密资源载荷**：
  * 与同批次变体 `com.callfrom29`（`9a1ac04b`）呈高度同构模板：极小存根 `classes.dex`（8,632 字节）配合随机化四 ABI 原生库 `libgMepE.so`，实际载荷封装于 1,039,520 字节的 `res/n2`（首部字节 `de ac 3f 6a 9c cf 06 72 96 75 6f c0 91 24 eb ab`）：
```text
lib/armeabi-v7a/libgMepE.so   (22,536 B)
lib/arm64-v8a/libgMepE.so     (17,968 B)
lib/x86/libgMepE.so           (16,428 B)
lib/x86_64/libgMepE.so        (19,168 B)
res/n2                        (1,039,520 B, encrypted payload)
classes.dex                   (8,632 B, stub loader)
```
* **原始二进制 `AndroidManifest.xml` 与组件配置还原**：
  * 直接读取未压缩 AXML 流及 `res/Wc.xml`、`res/FR.xml`、`res/x1.xml` 可提取完整关键声明：
```text
Package        : com.lessfire68
App Label      : Google Chrome (stored in resources.arsc)
Privileged Svc : AccessibilityService -> com.lessfire68.p013v (res/Wc.xml)
                 DeviceAdminReceiver  -> com.lessfire68.p095a (res/FR.xml)
                 NotificationListener -> com.lessfire68.p023y
UI Components  : com.lessfire68.NotificationPermAct (res/R5.xml, res/m6.xml), com.lessfire68.WebViewActivity (res/x1.xml), com.lessfire68.BotJobService
Key Perm Set   : FOREGROUND_SERVICE_MEDIA_PROJECTION, USE_FULL_SCREEN_INTENT, ACCESS_NOTIFICATION_POLICY,
                 MODIFY_AUDIO_SETTINGS, USES_POLICY_FORCE_LOCK, REORDER_TASKS, BROADCAST_SMS,
                 RECEIVE_WAP_PUSH, READ_SMS, SEND_SMS, USE_EXACT_ALARM, USE_FINGERPRINT
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态逆向直接整理）
* **真实下载样本**：
  * SHA-256：`73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/Coper_73aef1d852c9_73aef1d852c9c4001b1a7db673e03417d30f489e56db5813a8757866c2641028.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/Coper_73aef1d852c9c400.apk`
