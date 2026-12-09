# [sample] NGate_com.ghostnfc.client.opop35272586_af56cbeb（NGate / GhostNFC 冒充巴西司法机构 STJ 变体：极简 9 权限零无障碍纯 NFC IsoDep 近场贴卡中继窃密）

* **攻击类型**：Android NFC 贴卡中继型银行盗刷木马（`NGate` / `GhostNFC`） · 冒充司法政务机构 `STJ` 诱导侧载 + 极简 9 权限零无障碍规避拦截 + 采集银行卡 PIN 码并经 `IsoDep` 实时透传 EMV APDU 报文盗刷
* **活跃时间与地区**：2026-10-02 首次捕获 · 面向拉美/巴西地区（冒充巴西联邦高等司法法院 `STJ`，即 Superior Tribunal de Justiça），印证 `ghostnfc` 生成器从欧洲向拉美多地区定制扩展 · 原归档记录未披露具体受害人数、发案量与涉案金额
* **涉事软件与样本**：
  * **伪装应用**：`STJ`（冒充巴西联邦高等司法法院 Superior Tribunal de Justiça 政务/司法验证工具）
  * **包名与 SDK 级别**：`com.ghostnfc.client.opop35272586`（与同族样本 `com.ghostnfc.client.opop59405446` 同遵循 `com.ghostnfc.client.opop<8位数字>` 生成器命名模板；`minSdk=23` / `targetSdk=34`，体积 `13,102,853` 字节）
  * **签名证书**：`META-INF/CERT.RSA`，Android 调试证书自签名（`CN=Android Debug, O=Android, C=US`）
  * **恶意家族**：`NGate`（`GhostTap` / `ghostnfc` 生成器变体）
  * **权限与 DEX 能力**：Manifest 仅声明 `9` 项极简权限（含 `NFC`、`POST_NOTIFICATIONS`、`DUMP` 等，无短信权限、无通讯录权限、无 `BIND_ACCESSIBILITY_SERVICE`）；DEX 命中 `nfc_isodep_apdu`、`keyguard_pin_check`、`type_accessibility_overlay`、`a11y_find_by_id`、`a11y_find_by_text`
  * **SHA-256**：`af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/NGate_af56cbeba5bb_af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/NGate_af56cbeba5bb0e5b.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充巴西联邦高等司法法院 `STJ` 诱导极简权限侧载安装

* **行为序列与强迫交互**：
  1. 攻击者通过工业化包名生成器（`com.ghostnfc.client.opop<8位数字>` 模板）生成伪装为 `STJ`（巴西联邦高等司法法院 Superior Tribunal de Justiça）的验证客户端并投递诱导受害者侧载安装。
  2. 全包在 `AndroidManifest.xml` 中仅声明 `9` 项极简权限，不请求短信、通讯录或无障碍服务权限，从而在 Android 14（`targetSdk=34`）环境下绕过针对高危权限组合与无障碍服务的安装/授权拦截。
* **真实诱骗原话 / 界面文案**：

> **【应用桌面伪装名】**
> * `"STJ"`（冒充巴西联邦高等司法法院 Superior Tribunal de Justiça 官方缩写）

#### 阶段 2：引导输入银行卡 PIN 码并将实体卡紧贴手机背部 NFC 区域

* **行为序列与强迫交互**：
  1. 受害者打开伪装应用后，被社会工程学引导在界面中输入银行卡 PIN 码，并将实体非接触式银行卡紧贴手机背面 NFC 感应区域。
  2. 由于 `NFC` 在 Android 中属于普通权限、无需系统高危授权弹窗确认，应用可无障碍感地直接监听并读写靠近背部的实体银行卡芯片。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本地实样静态字节亦未硬编码明文提示词、URL 或 HTML 资产，推测相关引导文案或通信目标由运行期逻辑或动态配置处理）。

#### 阶段 3：`IsoDep.transceive()` 实时透传 EMV APDU 完成异地取现盗刷

* **行为序列与强迫交互**：
  1. 检测到实体银行卡贴近后，应用调用 `IsoDep.transceive()` 接口向卡片芯片下发并回传 EMV APDU 报文，将远端攻击者 ATM/POS 终端发来的实时交易挑战指令中继至受害者实体银行卡。
  2. 远端钱骡终端借助实时回传的芯片加密响应与第 2 阶段窃取的银行卡 PIN 码，在异地直接完成无卡取现或线下 POS 盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简权限面与无 HTML/无明文文本对抗**：
  * APK 实测体积 `13,102,853` 字节，内含 `3` 个 `classes.dex`（合计 `9,709,652` 字节），未命中常见加壳器；静态字节中未包含 HTML 资产、明文 URL 或密码框提示串。
  * Manifest 仅保留 `9` 项权限（包含 `NFC`、`POST_NOTIFICATIONS`、`DUMP`），无 `SMS` 与 `BIND_ACCESSIBILITY_SERVICE` 声明。
* **工业化生成器血缘与调试证书特征**：
  * 包名 `com.ghostnfc.client.opop35272586` 与同族样本 `com.ghostnfc.client.opop59405446`（`b17d030b`）完全一致地采用 `com.ghostnfc.client.opop<8位数字>` 命名模板，且均以 `CN=Android Debug, O=Android, C=US` 默认调试证书打包，证实其来自同一自动化多地区定制生成器。
* **DEX 敏感 API 锚点**：
  * DEX 层实测保留 `nfc_isodep_apdu`、`keyguard_pin_check`、`type_accessibility_overlay`、`a11y_find_by_id` 与 `a11y_find_by_text` 等调用痕迹，配合 `IsoDep` 底层芯片透传实现近场中继。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇由原样本归档记录及本地实样静态逆向整理；所属专题关联 [NGate 与 SuperCard X 近场 NFC 贴卡中继窃 PIN 案](../%5B%E9%87%91%E8%9E%8D%E6%AC%BA%E8%AF%88%5D%20Financial%20Fraud/05_NFC%E8%B4%B4%E5%8D%A1%E4%B8%AD%E7%BB%A7%E4%B8%8E%E5%8D%B3%E6%97%B6%E6%94%AF%E4%BB%98%E9%94%99%E4%BD%8D%E4%BB%A3%E4%BB%98/%E7%94%B5%E8%AF%9D%E7%9F%AD%E4%BF%A1%E4%B8%8E%E5%86%92%E5%85%85%E5%AE%98%E6%96%B9%E9%80%9A%E7%9F%A5/%5B%E4%BA%8B%E4%BB%B6%5D%20NGate%E4%B8%8ESuperCardX%E4%B8%8EWindRelay%E7%9A%84NFC%E8%B4%B4%E5%8D%A1%E4%B8%AD%E7%BB%A7%E7%AA%83PIN.md)）。
* **真实下载样本**：
  * **来源池**：MalwareBazaar（首次发现 `2026-10-02`）
  * **SHA-256**：`af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/NGate_af56cbeba5bb_af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/NGate_af56cbeba5bb0e5b.apk`
  * **本地历史归档样本路径**：[af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630.apk](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/af56cbeba5bb0e5b/af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630.apk)（加密归档包：[af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/af56cbeba5bb0e5b/af56cbeba5bb0e5b10af555f7380214d89f8f1bfcca229f2e713c7eb4a371630.zip)，密码 `infected`）
