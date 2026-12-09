# [sample] SuperCardX（`com.ykhcdsvo.rsgvutid` / `54eac45f`）冒充俄政务「Гос Услуги」的零无障碍 NFC 贴卡中继盗刷样本剖析

* **攻击类型**：Android 零无障碍 NFC 贴卡中继盗刷木马 · 仿冒官方电子政务验证应用诱导实体银行卡贴卡 + HCE 卡模拟实时中继与通知监听窃密
* **活跃时间与地区**：2025–2026 年（MalwareBazaar 捕获 `2025-2026`） · 俄罗斯及俄语区（冒充俄罗斯官方电子政务平台 `Гос Услуги Верификация клиента`） · 原文未披露具体发案数量与涉案金额
* **涉事软件与样本**：伪装应用名称 `Гос Услуги Верификация клиента` | 包名 `com.ykhcdsvo.rsgvutid` | `minSdk=24` / `targetSdk=34`（包体约 23.5 MB） | 自签证书 `Common Name: YQ, Organization: IU, Country: US` | 所属恶意家族 `SuperCardX`（`SuperCard X+`） | 核心原生库与服务：`libnfcgate.so`、`com.ykhcdsvo.rsgvutid.nfc.hce.ApduService`（`HostApduService`）、`NotificationListenerService` | 极简权限（全清单仅 10 项核心权限，含 `SYSTEM_ALERT_WINDOW` 等，完全零无障碍服务声明） | SHA-256：`54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed` | 本地样本归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX_54eac45f3f5a_54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX_54eac45f3f5ac121.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒俄政务门户与零无障碍权限隐蔽落地

* **行为序列与强迫交互**：
  1. 样本以随机双段包名 `com.ykhcdsvo.rsgvutid` 与一次性自签证书（`CN=YQ, O=IU, C=US`）封装，对外伪装为俄罗斯官方电子政务身份核验应用 `Гос Услуги Верификация клиента`。
  2. 适配至 Android 14（`targetSdk=34`），在 Manifest 中刻意绕开 `BIND_ACCESSIBILITY_SERVICE` 无障碍权限，仅注册 `HostApduService`（`com.ykhcdsvo.rsgvutid.nfc.hce.ApduService`）与 `NotificationListenerService` 以极简 10 权限结构规避传统启发式高危评分。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装前社交工程引流的具体话术。

#### 阶段 2：高仿「гос услуги」欢迎页与 NFC 强制开启提示

* **行为序列与强迫交互**：
  1. 受害者打开应用后呈现仿俄罗斯电子政务门户视觉的界面，顶部配有蓝红配色的盾形 `гос услуги` 标志与俄文欢迎标题。
  2. 若手机 NFC 功能未打开或环境不支持，屏幕中央立即弹出白色 `Warning` 对话框阻断后续流程，催促用户开启 NFC 后点击 `OK` 继续。
* **真实诱骗原话 / 界面文案**：

> **【仿政务门户欢迎页与 NFC 警告框（真机实拍）】**
> * `"гос услуги / Добро пожаловать"`（国家服务 / 欢迎）
> * `"Warning: Your device does not support NFC or you turned it off. Please enable NFC. / OK"`（警告：您的设备不支持 NFC 或您已将其关闭。请开启 NFC。/ 确定）

![阶段 2 实景（本机实拍）：仿俄罗斯电子政务门户页顶部显示盾形 `"гос услуги"` 标志与 `"Добро пожаловать"` 标题，前置白色 `Warning` 对话框提示开启 NFC](../../../assets/samples/android/54eac45f3f5a_emu_step1.png)

#### 阶段 3：假政务核验诱导贴卡中继与银行卡 PIN 码窃取

* **行为序列与强迫交互**：
  1. 开启 NFC 后，假政务核验界面诱导受害者将实体银行卡贴近手机背面并输入 4 位银行卡 PIN 码以完成所谓官方身份或账户验证。
  2. 样本内部通过 `libnfcgate.so` 与 `ApduService`（`HostApduService`）建立基于 HCE 卡模拟的实时 NFC 中继通道，将实体卡片交互数据与输入的 PIN 码同步回传至远端攻击者控制端完成 ATM 取现或 POS 盗刷；同时借助通知监听权限截获银行短信/推送确认通知。
* **真实诱骗原话 / 界面文案**：原文转述界面诱导话术为要求用户“将银行卡贴近手机背面并输入 4 位卡密”；样本包内另有开源 NFCGate 原始字符串残余：

> **【包内开源 NFCGate 原文残余声明（静态资源提取）】**
> * `"<p><b>DISCLAIMER</b>: This application was built for research purposes only."`（免责声明：本应用仅出于研究目的而构建。）

---

### 真实样本静态逆向与代码对抗特征

* **DEX 结构与极简权限绕过**：未加壳标准 APK（含 2 个未加壳 DEX，总计 `14,638,464` 字节），包体约 23.5 MB，`minSdk=24` -> `targetSdk=34`。全清单不声明 `BIND_ACCESSIBILITY_SERVICE`，仅注册 `com.ykhcdsvo.rsgvutid.nfc.hce.ApduService`（`HostApduService`）与 `NotificationListenerService` 等极简 10 项核心权限（离线字节取证清单含 `SYSTEM_ALERT_WINDOW` 等共 13 项）。
* **学术工具武器化铁证**：原生库直接夹带开源项目 NFCGate 的核心二进制库 `libnfcgate.so`，且字符串资源中完整保留 `about_text: "<p><b>DISCLAIMER</b>: This application was built for research purposes only."` 原文，确证 `SuperCard X+` 为开源 NFCGate 的商业化改包恶意分支。
* **DEX 敏感 API 命中**：DEX 明文检出 10 项高敏 API，包括 `nfc_host_apdu`、`nfc_isodep_apdu`、`notif_listener_jump`、`keyguard_pin_check`、`webview_js_interface`、`a11y_find_by_id`、`a11y_find_by_text`、`dynamic_dex_loader`、`type_accessibility_overlay`、`vpn_service_prepare`；包内嵌入 1 份 HTML/JS 资产。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部网页报告（本篇基于本地捕获样本静态逆向与真机动态实测归档，关联事件见 [NGate 与 SuperCardX 与 WindRelay 的 NFC 贴卡中继窃 PIN](<./[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md>)）。
* **真实下载样本**：
  * SHA-256：`54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed`
  * 本地样本总库路径（归档压缩包）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX_54eac45f3f5a_54eac45f3f5ac121c74c2ef66923cd3da5a5dc8b03bf3e4c43935fcc1e5f6eed.zip`
  * 本地样本总库路径（APK 载荷）：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX_54eac45f3f5ac121.apk`
