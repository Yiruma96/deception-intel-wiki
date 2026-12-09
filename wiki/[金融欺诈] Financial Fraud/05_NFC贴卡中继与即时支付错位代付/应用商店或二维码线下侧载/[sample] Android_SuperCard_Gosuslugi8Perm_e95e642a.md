# [sample] Android_SuperCard_Gosuslugi8Perm_e95e642a（SuperCard X+ 冒充俄罗斯政务门户 Госуслуги 的 8 权限零无障碍 NFC 中继木马实样剖析）

* **攻击类型**：密码框诱导 · Android 零无障碍极简权限政务马甲 NFC 贴卡中继与银行卡凭据窃取木马（基于开源 NFCGate 模板与 `HostApduService`）
* **活跃时间与地区**：2025–2026 年捕获（MalwareBazaar 归档） · 面向俄罗斯电子政务与银行用户 · 单包实样体积 `21,269,931` 字节（约 21.2 MB，内含 2 个未加壳 DEX 共 `14,638,872` 字节）
* **涉事软件与样本**：
  * **伪装标识与包名**：显示名 `Госуслуги`（冒充俄罗斯国家级电子政务门户） · 包名 `com.vkkbewdw.lxuztpyx` · `targetSdk=34`
  * **所属恶意家族**：`SuperCardX-NFC`（`SuperCard X+`）
  * **签名证书 Subject**：`Common Name: ZG, Organization: IU, Country: US`
  * **权限与能力配置**：零无障碍服务声明（`a11y=0`），Manifest 精简声明 `8`–`10` 项权限并声明 `HostApduService` 与 `READ_SMS`；DEX 静态命中 `nfc_host_apdu`、`nfc_isodep_apdu`、`keyguard_pin_check`、`dynamic_dex_loader`、`a11y_find_by_id`、`a11y_find_by_text`；内嵌 HTML/JS 资产 1 份，且资源池原封不动保留开源 `NFCGate` 免责声明文本
  * **样本哈希**：SHA-256 `e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX-NFC_e95e642a99f9_e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX-NFC_e95e642a99f9c281.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：国家级电子政务门户伪装与极简权限落地

* **行为序列与强迫交互**：
  1. 攻击者将木马伪装为俄罗斯国家级电子政务平台 `Госуслуги`（包名 `com.vkkbewdw.lxuztpyx`），采用极简 8 权限零无障碍架构并适配 `targetSdk=34`，与同批俄语区央行护卡（`f788b353`）及联邦税务局（`0e2aee7b`）变体共同构成政务马甲 NFC 盗刷序列，借国民级政务入口信任诱导下载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外链分发具体话术。

#### 阶段 2：政务主题欢迎页与 NFC 硬件检测提示

* **行为序列与强迫交互**：
  1. 应用启动后渲染深绿色政务欢迎界面，顶部印有 `гос услуги` 官方风格徽标及银行卡图形背景。
  2. 启动即检查终端 NFC 支持与开关状态；在未开启 NFC 时弹出英文 `Warning` 对话框要求用户立即启用 NFC。
* **真实诱骗原话 / 界面文案**：

> **【仿政务应用欢迎页与 NFC 检测弹窗文案】**
> * `"Добро пожаловать"`（欢迎）
> * `"Warning: Your device does not support NFC or you turned it off. Please enable NFC."`（警告：您的设备不支持 NFC 或已将其关闭，请启用 NFC。）

![阶段 2 实景（本机实拍）：SuperCard X+ 仿 Госуслуги 政务欢迎页与 NFC 检测提示弹窗（画面实景：深绿背景顶部印有“гос услуги”徽标及俄文“Добро пожаловать”与银行卡图案，前景弹出白色“Warning”弹窗提示“Your device does not support NFC or you turned it off. Please enable NFC.”并附“OK”按钮）](../../../assets/samples/android/e95e642a99f9_emu_step1.png)

#### 阶段 3：客户身份验证贴卡诱导与 PIN 采集

* **行为序列与强迫交互**：
  1. 应用随后切换至蓝绿斜切背景的客户核验页面，假借政务服务与账户关联验证名义，指导受害者将银行卡贴靠在手机背面进行近场读取，并结合 `keyguard_pin_check` 原语诱骗录入银行卡验证 PIN 信息。
* **真实诱骗原话 / 界面文案**：

> **【仿政务客户验证贴卡诱导文案】**
> * `"Верификация клиента"`（客户验证）
> * `"Для верификации, удерживайте карту банка у задней стенки смартфона."`（为完成验证，请将银行卡贴靠在智能手机背面。）

![阶段 3 实景（本机实拍）：仿 Госуслуги 客户验证贴卡页面与 NFC 提示弹窗（画面实景：蓝绿斜切背景顶部展示“гос услуги”徽标，正文为俄文“Верификация клиента”及“Для верификации, удерживайте карту банка у задней стенки смартфона.”说明，前景叠有“Warning”弹窗与“OK”按钮）](../../../assets/samples/android/e95e642a99f9_emu_step2.png)

#### 阶段 4：HostApduService 近场卡数据中继与短信截获

* **行为序列与强迫交互**：
  1. 木马通过声明的 `HostApduService`（`nfc_host_apdu` / `nfc_isodep_apdu`）与动态加载的 DEX 模块实时中继近场读取到的银行卡 APDU 交易数据至远端控制端，供同伙在 ATM 或 POS 端同步盗刷/取现，并结合 `READ_SMS` 权限监控银行通知与校验短信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **未加壳双 DEX 与极简权限设计**：本地实样经静态核验包含 2 个未加壳 DEX（总计 `14,638,872` 字节，无商用加壳特征），`targetSdk=34`，仅声明 `8`–`10` 项权限且完全不声明无障碍服务，专门规避基于传统高危权限计数或无障碍服务签名的静态拦截规则。
* **开源 NFCGate 模板铁证与核心原语**：资源池中竟原封不动残留开源 NFCGate 项目免责声明明文（`"DISCLAIMER: This application was built for..."`）；DEX 明文命中 `nfc_host_apdu`、`nfc_isodep_apdu`、`keyguard_pin_check`、`dynamic_dex_loader`、`a11y_find_by_id`、`a11y_find_by_text`；Manifest 声明 `HostApduService` 与 `READ_SMS`，内嵌 1 份 HTML/JS 资产。
* **伪造签名指纹**：签名证书主体为极简伪造字段 `CN=ZG, O=IU, C=US`，与俄罗斯国家政务门户 `Госуслуги` 官方发布主体毫无关联。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（2025–2026 年捕获）
  * 完整 SHA-256：`e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX-NFC_e95e642a99f9_e95e642a99f9c281a9355441ba062de9239ba0f8464a862bfa61db371ea38436.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX-NFC_e95e642a99f9c281.apk`
