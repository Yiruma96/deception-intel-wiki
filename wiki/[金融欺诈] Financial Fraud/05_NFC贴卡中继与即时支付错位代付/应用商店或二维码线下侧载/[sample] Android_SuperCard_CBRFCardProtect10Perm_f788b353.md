# [sample] Android_SuperCard_CBRFCardProtect10Perm_f788b353（SuperCard X+ 冒充俄罗斯央行护卡工具 Защита Карт ЦБРФ 的零无障碍 NFC 中继木马实样剖析）

* **攻击类型**：密码框诱导 · Android 零无障碍极简权限 NFC 贴卡中继与银行卡 PIN 窃取木马（基于开源 NFCGate 模板与 `HostApduService` 近场卡仿真）
* **活跃时间与地区**：2025–2026 年捕获（MalwareBazaar 归档） · 面向俄罗斯移动金融用户 · 单包实样体积 `21,790,123` 字节（约 21.7 MB，内含 2 个未加壳 DEX 共 `14,638,464` 字节）
* **涉事软件与样本**：
  * **伪装标识与包名**：显示名 `Защита Карт ЦБРФ`（冒充俄罗斯中央银行官方银行卡防盗保护工具） · 包名 `com.bxqnajea.fprdbjts` · `targetSdk=34`
  * **所属恶意家族**：`SuperCardX-NFC`（`SuperCard X+`）
  * **签名证书 Subject**：`Common Name: TE, Organization: KT, Country: US`
  * **权限与能力配置**：零无障碍服务声明（`a11y=0`），Manifest 精简声明 `10`–`13` 项权限并包含 `SYSTEM_ALERT_WINDOW` 与 `HostApduService`；DEX 静态命中 `nfc_host_apdu`、`nfc_isodep_apdu`、`keyguard_pin_check`、`dynamic_dex_loader`、`a11y_find_by_id`、`a11y_find_by_text`；内嵌 HTML/JS 资产 1 份，且资源池残留开源 `NFCGate` 免责声明文本
  * **样本哈希**：SHA-256 `f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX-NFC_f788b3536222_f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX-NFC_f788b35362229427.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假央行防盗工具伪装与极简权限落地

* **行为序列与强迫交互**：
  1. 攻击者将 21.7 MB 的木马应用伪装为俄罗斯央行官方银行卡保护工具 `Защита Карт ЦБРФ`（包名 `com.bxqnajea.fprdbjts`），将 `targetSdk` 设为 `34` 并刻意省去无障碍权限申请，仅保留 `10` 余项最小权限集以降低安装与权限审查警戒。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段分发引流具体话术。

#### 阶段 2：冷启动央行主题欢迎页与 NFC 强制启用弹窗

* **行为序列与强迫交互**：
  1. 应用冷启动后展示深灰色金属质感背景、顶部印有俄罗斯双头鹰徽标的俄文仿央行欢迎页面。
  2. 应用随即检测终端 NFC 硬件与开关状态；若检测到设备不支持或未开启 NFC，立即弹出白色 `Warning` 警告框提示用户启用 NFC 功能，确保后续近场读卡环节可正常推进。
* **真实诱骗原话 / 界面文案**：

> **【仿央行应用欢迎页与 NFC 开启提示文案】**
> * `"Добро пожаловать"`（欢迎）
> * `"Warning: Your device does not support NFC or you turned it off. Please enable NFC."`（警告：您的设备不支持 NFC 或已将其关闭，请启用 NFC。）

![阶段 2 实景（本机实拍）：SuperCard X+ 仿俄罗斯央行护卡工具欢迎页与 NFC 检测提示弹窗（画面实景：深灰色背景顶部展示双头鹰圆形徽标与俄文“Добро пожаловать”，前景覆盖白色“Warning”弹窗提示“Your device does not support NFC or you turned it off. Please enable NFC.”并附“OK”按钮）](../../../assets/samples/android/f788b3536222_emu_step1.png)

#### 阶段 3：客户认证贴卡诱导与银行卡 PIN 码窃取

* **行为序列与强迫交互**：
  1. 进入核心业务页后，应用以“俄罗斯央行银行卡防盗保护客户认证”为名义，在界面提示受害者将银行卡贴靠至智能手机背面 NFC 感应区。
  2. 结合包内 `keyguard_pin_check` 等验证原语与配套诱导流程，套取受害者银行卡 PIN 码以完成后续取现所需全部要素。
* **真实诱骗原话 / 界面文案**：

> **【仿央行客户验证贴卡诱导文案】**
> * `"Верификация клиента"`（客户验证）
> * `"Для верификации, удерживайте карту банка у задней стенки смартфона."`（为完成验证，请将银行卡贴靠在智能手机背面。）

![阶段 3 实景（本机实拍）：仿央行客户验证贴卡诱导页与 NFC 检测提示（画面实景：浅灰双头鹰徽标背景显示俄文标题“Верификация клиента”与“Для верификации, удерживайте карту банка у задней стенки смартфона.”说明，前景叠有“Warning”NFC 提示弹窗与“OK”按钮）](../../../assets/samples/android/f788b3536222_emu_step2.png)

#### 阶段 4：HostApduService 近场数据实时中继与 ATM 盗刷

* **行为序列与强迫交互**：
  1. 受害者贴卡并输入 PIN 后，木马后台利用注册的 `HostApduService`（`nfc_host_apdu` / `nfc_isodep_apdu`）及动态 DEX 加载模块（`dynamic_dex_loader`）实时捕获银行卡 NFC APDU 交互数据并回传控制端。
  2. 攻击者侧设备模拟卡数据在 ATM 终端实时转发响应，配合窃取的 PIN 码直接完成现金盗取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双 DEX 未加壳与零无障碍结构**：本地实样经静态取证为标准未加壳 APK，包含 2 个未加壳 DEX（总计 `14,638,464` 字节，无商用加壳特征），`targetSdk=34`，仅声明 `10`–`13` 项权限且完全移除无障碍服务声明，以此绕过依赖高权限数量或无障碍服务的常规检测规则。
* **NFC 中继原语与开源模板残留**：DEX 明文命中 `nfc_host_apdu`、`nfc_isodep_apdu`、`keyguard_pin_check`、`dynamic_dex_loader`、`a11y_find_by_id`、`a11y_find_by_text`；Manifest 命中 `SYSTEM_ALERT_WINDOW`；包内附带 1 份内嵌 HTML/JS 资产，且资源池中仍原样残留开源 NFCGate 项目免责声明文本。
* **极简伪造签名**：签名证书仅包含简短占位信息 `CN=TE, O=KT, C=US`，与所冒充的俄罗斯央行机构身份完全背离。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（2025–2026 年捕获）
  * 完整 SHA-256：`f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX-NFC_f788b3536222_f788b3536222942754f586169650c6b38f8d5a7d0d831fb104c913995d1b42ef.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX-NFC_f788b35362229427.apk`
