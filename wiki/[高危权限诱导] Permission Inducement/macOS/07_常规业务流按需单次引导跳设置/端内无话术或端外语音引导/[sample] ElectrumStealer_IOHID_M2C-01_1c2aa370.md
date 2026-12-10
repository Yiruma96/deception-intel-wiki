# [sample] ElectrumStealer 携带真实 Developer ID 签名伪装 Electrum 钱包借 IOHIDManagerCreate 全局键盘监听窃密样本（electrum-4.0.9.dmg / 1c2aa370）

* **攻击类型**：高危权限诱导 · macOS 钱包仿冒、Developer ID 签名绕过、密码框助记词窃取与 Input Monitoring 全局键盘监听越权
* **活跃时间与地区**：收录于 Objective-See macOS 恶意软件样本库（`M2C-01`）· 具体活跃时间段、波及地区及涉案金额原文未披露
* **涉事软件与样本**：恶意家族 `ElectrumStealer`（Objective-See 编号 `M2C-01`，外部线索关联 `OSX.ElectrumStealer`）；载体文件 `ElectrumStealer/electrum-4.0.9.dmg`（归档内另含 `readMe.txt`）；伪装应用名与版本 `Electrum 4.0.9`；签名特征 `Developer ID`；核心监听接口 `IOHIDManagerCreate`（触发 macOS `Input Monitoring` 输入监听 TCC 授权）；定向窃取关键词 `mnemonic`、`electrum`、`ELECTRUM`；SHA-256 `1c2aa370007ff12607d75706283310c137e4a0219094fff606b2b3a03e07fbae`（本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ElectrumStealer_1c2aa370007ff126.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借假更新弹窗或搜索引流投递带 Developer ID 签名的 DMG 镜像

* **行为序列与强迫交互**：
  1. 攻击者以官方比特币轻钱包版本号命名分发镜像 `electrum-4.0.9.dmg`，并在归档内附带 `readMe.txt` 营造官方或常规技术分发物观感，诱使目标用户在假 Electrum 强制升级提示或搜索引擎广告导流下下载侧载。
  2. 根据 `M2C-01` 样本档案记录，该 `electrum-4.0.9.dmg` 携带有效的 Apple `Developer ID` 签名（`code_signing_hints = ["ElectrumStealer/electrum-4.0.9.dmg:Developer_ID"]`），可绕过 macOS Gatekeeper 针对未签名软件的「无法验证开发者」强阻断提示，降低受害者戒心。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪造钱包解锁与恢复界面直接骗取口令与助记词

* **行为序列与强迫交互**：
  1. 档案记录该样本以 py2app 打包呈现完整 Electrum 桌面客户端界面，外观与官方 Electrum 钱包高度相似。
  2. 应用启动后诱导受害者执行钱包「解锁」或「恢复」操作，并在原生界面密码框中输入钱包解密口令与 12/24 词助记词（`mnemonic`）。
  3. 植入在 py2app Python 运行时字节码（`.pyc`）中的恶意逻辑直接截获用户输入的凭据。
* **真实诱骗原话 / 界面文案**：实机交互向导逐字文案包括 `"How do you want to connect to a server?"`、`"Do you want to create a new seed, or to restore a wallet using an existing seed?"` 以及助记词窃取页 `"Please enter your seed phrase in order to restore your wallet."`。

![阶段 2 实景 1（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：从 `electrum-4.0.9.dmg` 直接启动携带 Developer ID 签名的木马化 `Electrum.app`，绕过 Gatekeeper 拦截并展示与官方一致的 `Electrum - Install Wizard` 服务器连接向导](../../../../assets/samples/macos/1c2aa370007f_sequoia_ai_step1.png)

![阶段 2 实景 2（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：向导推进至 `Keystore` 密钥库选择页，提供 `Create a new seed`、`I already have a seed`、`Use a master key` 与 `Use a hardware device` 四个分支诱导用户导入现有资产](../../../../assets/samples/macos/1c2aa370007f_sequoia_ai_step2.png)

![阶段 2 实景 3（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：选择 `Use a hardware device` 后进入 `Hardware Keystore` 硬件钱包探测页（触发底层 IOHID 外设扫描流程，提示 `"No hardware device detected. To trigger a rescan, press 'Next'."`）](../../../../assets/samples/macos/1c2aa370007f_sequoia_ai_step3.png)

![阶段 2 实景 4（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：选择 `I already have a seed` 后直达 `Enter Seed` 助记词输入页（`"Please enter your seed phrase in order to restore your wallet."`），直接截获用户录入的 12/24 词恢复短语](../../../../assets/samples/macos/1c2aa370007f_sequoia_ai_step4.png)

#### 阶段 3：调用底层 HID 接口诱导开启全局键盘监听（Input Monitoring）

* **行为序列与强迫交互**：
  1. 除自身前景钱包窗口外，样本进一步调用 macOS 底层 IOKit 接口 `IOHIDManagerCreate` 并注册输入值回调，企图实现跨应用全局键盘监听。
  2. 该调用在现代 macOS 中触发「隐私与安全性 → 输入监听（Input Monitoring）」系统授权需求，引导用户在系统设置中为其勾选开启开关，从而连带窃取用户在浏览器、交易所、其他钱包或密码管理器中的全部击键内容。
* **真实诱骗原话 / 界面文案**：

> **【macOS 系统「输入监听」授权界面说明原文（系统机制参照）】**
> * `"Allow the applications below to monitor input from your keyboard even while using other applications."`（允许下方应用在您使用其他应用时监听来自您键盘的输入。）

![阶段 3 实景（macOS 系统机制参照）：系统设置「隐私与安全性 → 输入监听（Input Monitoring）」授权列表页，开启后应用即可跨进程全局监听键盘输入](../../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

#### 阶段 4：钱包凭据与键盘记录数据外传

* **行为序列与强迫交互**：
  1. 截获的助记词、钱包口令及全局击键内容构成完整的加密资产接管凭据并外传至攻击者控制端。
  2. 因本地归档内 `electrum-4.0.9.dmg` 尚未执行挂载解包，具体回传域名与持久化路径未在本地静态元数据中直接提取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **本地归档封装结构**：本地 `ElectrumStealer.zip`（`41,471,104` 字节）包含 2 个成员：`ElectrumStealer/electrum-4.0.9.dmg`（UDIF DMG 容器）与 `ElectrumStealer/readMe.txt`（`340` 字节）。
* **外部线索文本（`readMe.txt`）**：`readMe.txt` 内记录了 `hxxps://blog[.]malwarebytes[.]com/detections/osx-electrumstealer/` 与 `hxxps://lordx64[.]medium[.]com/` 两篇分析文章链接，以及关联 VirusTotal 哈希 `313efd…` 的 `electrum-4[.]0[.]9[.]dmg` 引用线索。
* **静态分析边界说明**：本地离线审计尚未对该 UDIF DMG 执行挂载及内层 Mach-O 解包；因此 `Developer ID` 签名提示、py2app（`.pyc`）封装形态及 `IOHIDManagerCreate` / `mnemonic` 指标均系引用同 SHA-256 对应的 Objective-See `M2C-01` 样本档案记录，尚待后续挂载 DMG 与解析 Mach-O 符号表进行本地字节级复核。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 暂无外部抓取网页原文（归档内 `readMe.txt` 附带外部技术分析线索：`hxxps://blog[.]malwarebytes[.]com/detections/osx-electrumstealer/`、`hxxps://lordx64[.]medium[.]com/`）
* **真实下载样本**：
  * SHA-256：`1c2aa370007ff12607d75706283310c137e4a0219094fff606b2b3a03e07fbae`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ElectrumStealer_1c2aa370007ff126.zip`
