# [sample] Android_SuperCard_RussianFNS_8Perm_0e2aee7b（SuperCard X+ 冒充俄罗斯联邦税务局 ФНС 的 8 权限零无障碍 HCE 卡中继木马实样剖析）

* **攻击类型**：密码框诱导 · Android 零无障碍极简权限政务马甲 NFC 贴卡中继与银行卡 PIN 窃取木马（基于 `HostApduService` HCE 卡仿真中继）
* **活跃时间与地区**：2025–2026 年捕获（MalwareBazaar 归档） · 面向俄罗斯税务及金融用户 · 单包实样体积 `24,681,899` 字节（约 24.6 MB，内含 2 个未加壳 DEX 共 `14,638,872` 字节）
* **涉事软件与样本**：
  * **伪装标识与包名**：显示名 `ФНС`（冒充俄罗斯联邦税务局 `Федеральная налоговая служба`） · 包名 `com.oknzathz.ttkraydk` · `targetSdk=34`
  * **所属恶意家族**：`SuperCardX-NFC`（`SuperCard X+`）
  * **签名证书 Subject**：`Common Name: SU, Organization: SM, Country: US`
  * **权限与能力配置**：零无障碍服务声明（`a11y=0`），Manifest 精简声明 `8`–`10` 项权限，显式注册 `HostApduService`（`hce=1`）并声明 `READ_SMS`；DEX 静态命中 `nfc_host_apdu`、`nfc_isodep_apdu`、`keyguard_pin_check`、`dynamic_dex_loader`、`a11y_find_by_id`、`a11y_find_by_text`；内嵌 HTML/JS 资产 1 份，`badpack=False`
  * **样本哈希**：SHA-256 `0e2aee7b6cf50249520f0f824ea52f7770e2d2a791f0e6d94c514b11ed482fa4`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX-NFC_0e2aee7b6cf5_0e2aee7b6cf50249520f0f824ea52f7770e2d2a791f0e6d94c514b11ed482fa4.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX-NFC_0e2aee7b6cf50249.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：联邦税务局马甲伪装与极简权限落地

* **行为序列与强迫交互**：
  1. 攻击者将 24.6 MB 木马应用冒充俄罗斯联邦税务局官方工具 `ФНС`（包名 `com.oknzathz.ttkraydk`），适配 `targetSdk=34` 并把权限压低至 8–10 项同时去除无障碍声明，以躲避常规权限权重模型；该变体与俄罗斯央行护卡（`f788b353`）、政务门户（`e95e642a`）共同构成跨政务马甲 NFC 中继家族。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外链投放具体话术。

#### 阶段 2：税务节庆欢迎页与 NFC 开关强制提示

* **行为序列与强迫交互**：
  1. 冷启动后，应用渲染带有圣诞树背景与顶部蓝色 `ФЕДЕРАЛЬНАЯ НАЛОГОВАЯ СЛУЖБА` 双头鹰徽标的欢迎界面。
  2. 检测到终端未开启或不支持 NFC 时，立即弹出英文 `Warning` 对话框提示用户启用 NFC 硬件开关，确保后续卡片读取可执行。
* **真实诱骗原话 / 界面文案**：

> **【仿联邦税务局欢迎页与 NFC 检测弹窗文案】**
> * `"Добро пожаловать"`（欢迎）
> * `"Warning: Your device does not support NFC or you turned it off. Please enable NFC."`（警告：您的设备不支持 NFC 或已将其关闭，请启用 NFC。）

![阶段 2 实景（本机实拍）：SuperCard X+ 仿 ФНС 联邦税务局欢迎页与 NFC 提示弹窗（画面实景：圣诞树灯光背景顶部显示蓝色“ФЕДЕРАЛЬНАЯ НАЛОГОВАЯ СЛУЖБА”徽标与“Добро пожаловать”标题，前景白色“Warning”弹窗提示“Your device does not support NFC or you turned it off. Please enable NFC.”并附“OK”按钮）](../../../assets/samples/android/0e2aee7b6cf5_emu_step1.png)

#### 阶段 3：客户核验贴卡引导与 PIN 采集

* **行为序列与强迫交互**：
  1. 应用进入客户身份验证视图，继续沿用带有联邦税务局徽标的圣诞装饰背景，以税务/客户核验名义引导受害者将实体银行卡贴靠在手机背面感应区，并配合包内 PIN 检查原语收集银行卡口令。
* **真实诱骗原话 / 界面文案**：

> **【仿联邦税务局客户验证贴卡诱导文案】**
> * `"Верификация клиента"`（客户验证）
> * `"Для верификации, удерживайте карту банка у задней стенки смартфона."`（为完成验证，请将银行卡贴靠在智能手机背面。）

![阶段 3 实景（本机实拍）：仿 ФНС 客户验证贴卡页面与 NFC 提示弹窗（画面实景：圣诞装饰背景顶部展示“ФЕДЕРАЛЬНАЯ НАЛОГОВАЯ СЛУЖБА”徽标，正文显示俄文“Верификация клиента”与“Для верификации, удерживайте карту банка у задней стенки смартфона.”贴卡指引，前景叠有“Warning”弹窗与“OK”按钮）](../../../assets/samples/android/0e2aee7b6cf5_emu_step2.png)

#### 阶段 4：HCE 卡仿真中继与资金收割

* **行为序列与强迫交互**：
  1. 借助 Manifest 注册的 `HostApduService`（`hce=1`）与动态 DEX 模块，木马将近场捕获的银行卡 APDU 通信报文实时中继至攻击者控制端，协同所获取的银行卡 PIN 在线下终端或 ATM 直接盗取现金，并可利用 `READ_SMS` 监控金融交易短信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **极简 8 权限与未加壳结构**：实样包含 2 个未加壳 DEX（总计 `14,638,872` 字节，无商用加壳特征，`badpack=False`），`targetSdk=34`，Manifest 仅声明 `8`–`10` 项权限且完全不含无障碍服务声明，体现 2025–2026 年 NFC 中继木马通过压缩权限面规避静态检测的典型演进特征。
* **HCE 中继与核心原语命中**：Manifest 显式注册 `HostApduService`（`hce=1`）并声明 `READ_SMS`；DEX 明文命中 `nfc_host_apdu`、`nfc_isodep_apdu`、`keyguard_pin_check`、`dynamic_dex_loader`、`a11y_find_by_id`、`a11y_find_by_text`；包内嵌入 1 份 HTML/JS 资产。
* **伪造证书指纹**：签名证书主体为简短伪造信息 `CN=SU, O=SM, C=US`，与俄罗斯联邦税务局官方证书完全不符。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为在野单包实样逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] NGate与SuperCardX与WindRelay的NFC贴卡中继窃PIN.md`）。
* **真实下载样本**：
  * 来源池：`MalwareBazaar`（2025–2026 年捕获）
  * 完整 SHA-256：`0e2aee7b6cf50249520f0f824ea52f7770e2d2a791f0e6d94c514b11ed482fa4`
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/raw_archives/SuperCardX-NFC_0e2aee7b6cf5_0e2aee7b6cf50249520f0f824ea52f7770e2d2a791f0e6d94c514b11ed482fa4.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/SuperCardX-NFC_0e2aee7b6cf50249.apk`
