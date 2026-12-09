# [sample] iOS SeaFlower 木马化 Coinbase Wallet IPA（零宽空格显示名 + 盗用印尼高校企业签与同形域外传实样 · 2334e9fc）

* **攻击类型**：其他用户行为诱骗（木马化钱包侧载、盗用企业描述文件信任诱导与同形域助记词窃密 / Initial Access / Credential Access）
* **活跃时间与地区**：2022-07-01 首次归档（Objective-See `local_objective_see` 样本集；`embedded.mobileprovision` 签名有效期为 `2021-11-11T15:42:42Z` 至 `2022-11-11T15:42:42Z`） · 面向未越狱 iOS 加密货币钱包用户；具体受害规模与涉案金额未在原档案披露
* **涉事软件与样本**：
  * **伪装应用与版本**：木马化 `Coinbase Wallet` v`25.6`（`CFBundleVersion=549`，主应用包 `Payload/Wallet.app`，实测 `.ipa` 体积 `37,414,964` 字节、含 `1,471` 个成员；外层归档 `SeaFlower.zip` SHA-256：`c86826bcbede0184e9e90d9f0a12279244934e7154d4720d055580955c89fa3e`）
  * **包名与零宽显示名**：`CFBundleIdentifier = com.xx.sdfdf`；`CFBundleName = Coinbase Wallet`；桌面显示名 `CFBundleDisplayName = Wallet\u200b`（嵌入 Unicode 零宽空格 U+200B）
  * **盗用企业签名与描述文件**：`embedded.mobileprovision`（Profile 名 `Malang`，UUID `7d201beb-c58a-4643-83a0-17cbfc03c44f`）盗用印度尼西亚高校 **Universitas Muhammadiyah Malang** 的 Apple Developer Enterprise Program 企业证书（`TeamID = 9MJG6A8RD7`，`application-identifier = 9MJG6A8RD7.com.app.dev.malang`，开启 `ProvisionsAllDevices = true` 全局免 UDID 分发）
  * **注入动态库与外传接口**：`Frameworks/` 内嵌入 `libWalletDylib.dylib`（`449,616` 字节）、`libsubstrate.dylib` 与 `libcycript.dylib`；`libWalletDylib.dylib` 内含三条回传接口：`hxxps://eth[.]lnfura[.]org/api/coinbase/ios/...`（以小写字母 `l` 仿冒官方 `infura.org`）、`hxxps://coinbase[.]maskwallet[.]cloud/api/coinbase/ios/...` 与 `hxxps://coinbase[.]wf/api/coinbase/ios/...`
  * **恶意家族与归属**：`SeaFlower (Trojanized-CoinbaseWallet)`（来源池：`local_objective_see`）
  * **SHA-256**：`2334e9fc13b6fe12a6dd92f8bd65467cf700f43fdb713a209a74174fdaabd2e2`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/SeaFlower_(Trojanized-CoinbaseWa_2334e9fc13b6_SeaFlower.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/SeaFlower_(Trojanized-CoinbaseWa_2334e9fc13b6fe12.ipa`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通过仿冒钱包下载页诱导企业签侧载安装

* **行为序列与强迫交互**：
  1. 攻击者通过仿冒 Coinbase Wallet 下载渠道向未越狱 iOS 用户投递二次打包的木马化钱包安装包（`Coinbase Wallet` v25.6）。
  2. 借助盗用印尼高校 `Universitas Muhammadiyah Malang` 的全局企业签名（`ProvisionsAllDevices=true`），恶意 `.ipa` 无需登记受害者设备 UDID 即可绕过 App Store 审核无限规模侧载。
* **真实诱骗原话 / 界面文案**：原文未披露下载页面具体引流原文（应用元数据以 `"Coinbase Wallet"` 及含零宽空格 U+200B 的 `"Wallet\u200b"` 冒充正版桌面图标）。

#### 阶段 2：引导受害者在系统设置中信任高校企业开发者证书

* **行为序列与强迫交互**：
  1. 安装完成后，因应用来自非 App Store 企业签分发，iOS 系统默认阻止直接运行。
  2. 攻击流程诱导受害者前往系统设置路径手动信任所附带的印尼高校企业开发者描述文件，使受害者主动放行二次注入后的恶意二进制与钩子框架。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档案记录安装引导步骤提示用户前往 iOS“设置 -> 通用 -> VPN与设备管理”手动点击信任该企业级开发者证书。

#### 阶段 3：高仿钱包界面诱导输入助记词并触发钩子截获

* **行为序列与强迫交互**：
  1. 受害者打开桌面名为 `Wallet\u200b` 的高仿钱包后，界面完整保留原版 `WalletEngine`、`HDWallet` 与助记词备份/导入交互视图，不易察觉异常。
  2. 当用户在“导入现有钱包”或“新建钱包”流程输入助记词时，随包注入的 `libWalletDylib.dylib`、`libsubstrate.dylib` 与 `libcycript.dylib` 即在应用层钩取助记词数据。
* **真实诱骗原话 / 界面文案**：原文未披露应用内额外伪造弹窗话术。

#### 阶段 4：向同形域与仿冒接口静默回传助记词盗取资产

* **行为序列与强迫交互**：
  1. 截获助记词后，`libWalletDylib.dylib` 直接通过 HTTPS 将其发送至以字母 `l` 冒充 `i` 的同形域名 `eth[.]lnfura[.]org`（仿冒以太坊节点服务 `infura.org`）以及 `coinbase[.]maskwallet[.]cloud`、`coinbase[.]wf` 下的 `/api/coinbase/ios/...` 接口，进而接管钱包并转空链上资产。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **企业签盗用、零宽字符标识与注入框架布局（提取自本地实样 `2334e9fc...ipa`，`37,414,964` 字节）**：
  * **核心对抗原理**：结合“非金融高校盗用企业证书 + U+200B 零宽字符显示名 + `libsubstrate` / `libcycript` 动态库注入 + 同形域外传接口”，绕过 App Store 审核并对桌面名称核验、开发者主体核查与流量域监控形成多层对抗。

```text
App Identity    : CFBundleName="Coinbase Wallet" | CFBundleDisplayName="Wallet\u200b" (U+200B)
Bundle & Ver    : CFBundleIdentifier="com.xx.sdfdf" | Version="25.6" (549) | 37,414,964 B
Enterprise Cert : TeamName="Universitas Muhammadiyah Malang" | TeamID="9MJG6A8RD7"
                  Profile="Malang" | ProvisionsAllDevices=true (2021-11-11 ~ 2022-11-11)
Injected Dylibs : Frameworks/libWalletDylib.dylib, libsubstrate.dylib, libcycript.dylib
Exfil Endpoints : hxxps://eth[.]lnfura[.]org/api/coinbase/ios/... (homoglyph of infura.org)
                  hxxps://coinbase[.]maskwallet[.]cloud/api/coinbase/ios/...
                  hxxps://coinbase[.]wf/api/coinbase/ios/...
```

* **防御缓解**：端侧与企业移动管理门控应对签名主体（高校或非关联行业 `TeamName`）与敏感金融品牌名显著错配、显示名含零宽不可见字符（U+200B）及随包附带 Substrate/Cycript 注入库的侧载 `.ipa` 直接判黑；网络层拦截向 `lnfura[.]org` 等高仿同形域及未知动态路径外传助记词。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案及本地实样 `SeaFlower_(Trojanized-CoinbaseWa_2334e9fc13b6fe12.ipa` 解包核验整理）
* **真实下载样本**：
  * **归档样本来源**：Objective-See 开源恶意软件归档库（来源池：`local_objective_see` · 原始交付路径记录：`SeaFlower/2334E9FC13B6FE12A6DD92F8BD65467CF700F43FDB713A209A74174FDAABD2E2.ipa`）
  * **SHA-256**：`2334e9fc13b6fe12a6dd92f8bd65467cf700f43fdb713a209a74174fdaabd2e2`（原始归档 `SeaFlower.zip` SHA-256：`c86826bcbede0184e9e90d9f0a12279244934e7154d4720d055580955c89fa3e`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/SeaFlower_(Trojanized-CoinbaseWa_2334e9fc13b6_SeaFlower.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/SeaFlower_(Trojanized-CoinbaseWa_2334e9fc13b6fe12.ipa`
  * **关联本地历史归档路径**：[SeaFlower_2334E9FC13B6FE12A6DD92F8BD65467CF700F43FDB713A209A74174FDAABD2E2.ipa](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2334e9fc13b6fe12/SeaFlower_2334E9FC13B6FE12A6DD92F8BD65467CF700F43FDB713A209A74174FDAABD2E2.ipa)；[SeaFlower.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/SeaFlower.zip)
