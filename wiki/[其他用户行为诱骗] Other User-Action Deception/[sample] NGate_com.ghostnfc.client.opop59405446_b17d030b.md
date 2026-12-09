# [sample] NGate_com.ghostnfc.client.opop59405446_b17d030b（NGate / GhostNFC Cliente：零无障碍极简权限 NFC 贴卡中继与银行卡 PIN 窃取样本）

* **攻击类型**：Android NFC 贴卡中继型银行盗刷木马（`NGate` / `GhostNFC`） · 钓鱼短信与伪造银行客服语音协同引流（常串联 PWA WebAPK 钓鱼） + 极简 9 权限零无障碍规避拦截 + 假“安全激活/核验”窃取 PIN 并经 `IsoDep` 实时中继盗刷
* **活跃时间与地区**：2026-06（证书签发时间 `2026-06-14`） · 面向葡萄牙语/西班牙语地区银行用户（桌面应用名 `GhostNFC Cliente`） · 原归档记录未披露具体受害人数、发案量与涉案金额
* **涉事软件与样本**：
  * **伪装应用**：`GhostNFC Cliente`（葡萄牙语/西班牙语客户读卡端标识）
  * **包名与 SDK 级别**：`com.ghostnfc.client.opop59405446`（`minSdk=23` / `targetSdk=34`，内含 `3` 个 `classes.dex` 共 `9,697,088` 字节）
  * **签名证书**：`META-INF/CERT.RSA`，Android 调试证书自签名（`CN=Android Debug, O=Android, C=US`，签发时间 `2026-06-14`）
  * **恶意家族**：`NGate`
  * **权限与 DEX 能力**：Manifest 实测共 `9` 项极简权限（含 `NFC`、`POST_NOTIFICATIONS`、`ACCESS_NETWORK_STATE`、`DUMP` 等；零 `BIND_ACCESSIBILITY_SERVICE`、零 `READ_SMS`、零 `SYSTEM_ALERT_WINDOW`）；DEX 包含 `android/nfc/tech/IsoDep`、`KeyguardManager`、`TYPE_ACCESSIBILITY_OVERLAY`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`
  * **SHA-256**：`b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/NGate_b17d030bee75_b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/NGate_b17d030bee752859.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：钓鱼短信与伪造银行风控客服语音协同引流

* **行为序列与强迫交互**：
  1. 攻击者冒充银行发送「账户风控冻结/银行卡升级提醒」钓鱼短信，或拨打伪造银行风控客服语音电话联系目标用户。
  2. 攻击者往往先引导受害者通过 PWA WebAPK 钓鱼页面输入网银登录凭据与银行卡 PIN 码，再进一步推送并引导安装原生 NFC 读卡中继应用 `GhostNFC Cliente`（`com.ghostnfc.client.opop59405446`）。
* **真实诱骗原话 / 界面文案**：

> **【应用名称】**
> * `"GhostNFC Cliente"`（葡萄牙语/西班牙语客户读卡端标识）
>
> **【原文转述话术】**
> * 冒充银行发送「账户风控冻结/银行卡升级提醒」钓鱼短信或通过假银行风控客服语音引导下载安装核验应用。

#### 阶段 2：极简权限免受限拦截侧载安装

* **行为序列与强迫交互**：
  1. 本样本适配 Android 14（`targetSdk=34`），在 Manifest 中仅声明 `NFC`、`POST_NOTIFICATIONS`、`ACCESS_NETWORK_STATE`、`DUMP` 等 `9` 项极简权限，不申请 `BIND_ACCESSIBILITY_SERVICE`、`READ_SMS` 或 `SYSTEM_ALERT_WINDOW`。
  2. 因为绕开了系统对无障碍服务与高危短信权限的「受限设置」管控，受害者从安装到启动均无复杂授权阻力，转化率较高。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪造「银行卡安全激活/核验」诱导输入 PIN 并贴卡读芯

* **行为序列与强迫交互**：
  1. 在伪造的「银行卡安全激活/核验」界面中，诱导受害者输入 4 位银行卡 PIN 码。
  2. 界面同步展示图文引导动画，指示受害者将实体芯片银行卡紧贴手机背部 NFC 感应区域并保持 10 秒不要移动。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 在伪造「银行卡安全激活/核验」界面引导用户输入 4 位银行卡 PIN 码，并提示「请将银行卡贴在手机背面保持 10 秒不要移动」。

#### 阶段 4：`IsoDep` 实时透传 EMV 芯片报文与异地 ATM/POS 盗刷

* **行为序列与强迫交互**：
  1. 当检测到实体银行卡靠近手机背部 NFC 天线时，样本立即调用 `android.nfc.tech.IsoDep` 接口，将远端攻击者 ATM/POS 终端发来的 EMV 挑战指令实时透传至受害者银行卡，并将芯片返回的加密密文回传。
  2. 攻击者在异地手持运行 POS 仿真端的设备模拟受害者实体银行卡，配合刚窃取的 4 位 PIN 码直接完成线下无卡取现或高额消费盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简低噪权限与零无障碍架构**：
  * `AndroidManifest.xml` 实测仅包含 `9` 项权限（关键权限为 `NFC`、`POST_NOTIFICATIONS`、`ACCESS_NETWORK_STATE` 与 `DUMP`），彻底剥离无障碍服务、短信读取与悬浮窗权限，规避传统银行木马权限基线检测。
* **容器结构与静态抗提取特征**：
  * APK 内含 `3` 个 `classes.dex`（合计 `9,697,088` 字节），未命中常见加壳器；静态包体内未保留 HTML 页面、明文 URL 或明文密码框字符串，仅存 `META-INF/CERT.RSA` 证书文件，界面与网络配置依赖运行期逻辑或外部协同环节完成。
* **调试签名证书与 DEX 能力指纹**：
  * 使用 `CN=Android Debug, O=Android, C=US`（签发时间 `2026-06-14`）测试调试证书打包；包名 `com.ghostnfc.client.opop59405446` 符合 `com.ghostnfc.client.opop<8位数字>` 自动化生成模板。
  * DEX 层直接引用 `android/nfc/tech/IsoDep`、`KeyguardManager`、`TYPE_ACCESSIBILITY_OVERLAY`、`findAccessibilityNodeInfosByViewId` 与 `findAccessibilityNodeInfosByText`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇由原样本归档记录及本地实样静态逆向整理；旧档案标注家族归因来源 MalwareBazaar / ESET）。
* **真实下载样本**：
  * **来源池**：MalwareBazaar（首次发现 `2026-06`）
  * **SHA-256**：`b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/NGate_b17d030bee75_b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/NGate_b17d030bee752859.apk`
  * **本地历史归档样本路径**：[b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.apk](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/b17d030bee752859/b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.apk)（加密归档包：[b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/b17d030bee752859/b17d030bee752859158181d586644569e40dfe13b0fd470f124829b5fbeddc26.zip)，密码 `infected`）
