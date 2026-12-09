# [sample] SuperCardX_io.dxpay.remotenfc_9b4d0782（SuperCard X+ 基于开源 NFCGate 改造的 HCE 双向卡模拟中继木马样本逆向剖析）

* **攻击类型**：其他用户行为诱骗（近场 NFC 贴卡中继盗刷） · 基于开源 NFCGate 二次武器化改造的 `io.dxpay.remotenfc` 双向 NFC Reader / HCE 卡模拟中继木马，结合 `libjiagu` / `npmanager` 加固逃逸实现实体银行卡信号远程中继
* **活跃时间与地区**：2025-08-12 首次捕获（MalwareBazaar 活跃采样） · 面向欧洲及多国实体非接触式银行卡持卡人（包内保留英文原版 DESFire 读卡避障说明 `assets/html/desfire-info.en.html`） · 样本文件大小 `5,663,563` 字节；原始单包档案未披露具体受害人数与涉案金额
* **涉事软件与样本**：
  * **伪装应用与核心服务**：`SuperCard X+`（包名 `com.rheyhrbhxjjdjeubdec.udbxhcard`，`minSdk=26` / `targetSdk=34`）；声明 `HostApduService`：`io.dxpay.remotenfc.xjoeewgomv.nfc.hce.ApduService`
  * **恶意家族**：`SuperCard X`（黑产租赁平台 MaaS 商业化变种，源自开源项目 NFCGate 二次改造）
  * **签名证书**：键盘随机字符自签名证书（`CN=fhhd, OU=nfnde, O=ddf, L=xdf, ST=hhh, C=ttt`）
  * **高危权限与能力**：Manifest 声明 `13` 项权限，涵盖 `NFC`、`BIND_NFC_SERVICE`、`CHANGE_NFC_STATE`、`DOWNLOAD_WITHOUT_NOTIFICATION`、`REQUEST_INSTALL_PACKAGES` 等；样本经 `libjiagu` 与 `npmanager` 双重加固（含 `assets/libjiagu.so` 等 `4` 个加固库，总 DEX 体积 `6,268,572` 字节）；静态特征检索命中 `nfc_host_apdu`、`nfc_isodep_apdu`、`device_admin_reset_pwd`、`a11y_find_by_text` 及无障碍相关字符串（注：因受加壳保护，具体方法体与无障碍/密码接口的实际调用路径尚待运行时或脱壳核验）
  * **SHA-256**：`9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/SuperCard_X_9b4d0782f275_9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SuperCard_X_9b4d0782f27576f1.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：MaaS 平台商业化打包投递与加固逃逸

* **行为序列与强迫交互**：
  1. 攻击者通过 SuperCard X+ 黑产租赁平台（MaaS）将开源 NFC 中继工具 NFCGate 二次武器化并重打包为 `io.dxpay.remotenfc` 系列服务端/客户端样本，随机生成包名 `com.rheyhrbhxjjdjeubdec.udbxhcard` 与键盘乱敲自签名证书（`CN=fhhd, OU=nfnde, O=ddf, L=xdf, ST=hhh, C=ttt`）。
  2. 为规避静态反编译与签名特征检测，APK 接入 `libjiagu` 与 `npmanager` 加固壳层，并申请 `DOWNLOAD_WITHOUT_NOTIFICATION` 与 `REQUEST_INSTALL_PACKAGES` 权限以支持静默更新或联动投递二阶段组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（加固后应用桌面显示名为 `"SuperCard X+"`）。

#### 阶段 2：受害者端实体银行卡 NFC 读卡与 DESFire 避障引导

* **行为序列与强迫交互**：
  1. 在受害者侧设备（Reader 读卡端）运行后，样本依赖 `NFC` 与 `CHANGE_NFC_STATE` 权限诱导受害者开启手机 NFC 功能并将实体非接触式支付卡贴近手机背部感应区。
  2. 包内明文保留源自开源 NFCGate 的说明资产 `assets/html/desfire-info.en.html`（`2,363` 字节），针对支付系统常见的 DESFire 智能卡读卡异常问题，指导用户在贴卡后通过界面按钮状态切换（变为 `Forget card`）完成重连避障与稳定读卡。
* **真实诱骗原话 / 界面文案**：

> **【包内开源 NFCGate 原始资产说明文案（`assets/html/desfire-info.en.html`）】**
> * `"DESFire cards - Known Bugs: Android has a bug which interferes with DESFire cards, a popular card for payment systems. Once you hold a card to the device, this button will change to read 'Forget card'..."`（英语：“DESFire 卡片 - 已知漏洞：Android 系统存在一个干扰 DESFire 卡片的漏洞，而该类卡片广泛用于支付系统。一旦您将卡片贴近设备，该按钮将变为显示 'Forget card'（忘记卡片）……”）

#### 阶段 3：`HostApduService` 双向卡模拟中继与异地刷卡/取现收割

* **行为序列与强迫交互**：
  1. 样本在 `AndroidManifest.xml` 中显式注册主机卡模拟（HCE）服务 `io.dxpay.remotenfc.xjoeewgomv.nfc.hce.ApduService`（绑定 `BIND_NFC_SERVICE`），使同一套代码框架同时具备 Reader（受害者端 `IsoDep` 读卡）与 HCE Emulator（钱骡端 `HostApduService` 模拟卡片响应）双向中继能力。
  2. 受害者贴卡产生的 EMV 非接触式交互 APDU 报文经由网络通道实时转发至远端钱骡持有的受控设备，钱骡在异地 POS 终端或 ATM 机前贴靠手机完成实体卡芯片克隆式盗刷或无卡取现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（中继通信及界面交互代码位于 `libjiagu` / `npmanager` 加固层保护的 DEX 内）。

---

### 真实样本静态逆向与代码对抗特征

* **开源 NFCGate 武器化同源实证**：
  * APK 资产目录完整留存 `assets/html/desfire-info.en.html`（`2,363` 字节），且核心 HCE 服务类名 `io.dxpay.remotenfc.xjoeewgomv.nfc.hce.ApduService` 直接暴露了黑产中继框架包路径 `io.dxpay.remotenfc`。
* **双端 NFC 权限与能力边界**：
  * Manifest 申请 `13` 项权限，包含 `NFC`、`BIND_NFC_SERVICE`、`CHANGE_NFC_STATE`、`DOWNLOAD_WITHOUT_NOTIFICATION` 与 `REQUEST_INSTALL_PACKAGES`。
  * DEX 特征扫描命中 `nfc_host_apdu`、`nfc_isodep_apdu`、`device_admin_reset_pwd`、`a11y_find_by_text` 及 `AccessibilityService` / `AccessibilityNodeInfo` 相关引用。
* **加固壳层与静态可见性边界**：
  * 包内携带 `assets/libjiagu.so` 等 `4` 个加固动态库，匹配 `libjiagu` 与 `npmanager` 加固特征（`total_dex_bytes=6,268,572`），导致完整方法体语义在未脱壳状态下不可直接展开，部分无障碍或凭据字符串命中的真实调用上下文需通过脱壳或运行时动态分析进一步确认。
* **自签名伪造证书**：
  * 使用键盘随意键入字段生成的自签名证书：`CN=fhhd, OU=nfnde, O=ddf, L=xdf, ST=hhh, C=ttt`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案基于 MalwareBazaar 捕获样本及本地静态逆向档案整理）。
* **真实下载样本**：
  * **来源池**：`live_malwarebazaar`
  * **SHA-256**：`9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/raw_archives/SuperCard_X_9b4d0782f275_9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Android/malicious_samples/payloads/SuperCard_X_9b4d0782f27576f1.apk`
  * **关联本地历史归档路径**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9b4d0782f27576f1\9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.apk`；`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9b4d0782f27576f1\9b4d0782f27576f10babc6cab612be97f292afc0b08a9a67e93c4b727c169430.zip`（归档解压密码 `infected`）
