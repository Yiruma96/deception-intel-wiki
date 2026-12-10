# [事件] MiningDropper全球模块化三阶段分包安装器借文件名派生密钥重组Split-APK双路投递BTMOB无障碍远控与挖矿载荷案

* **攻击类型**：高危权限诱导与模块化三阶段 Split-APK 投放（通过仿冒交通罚单、银行业务与通信充值钓鱼页诱导侧载篡改版开源应用，经原生反仿真检测、多层 XOR/AES 文件名派生密钥解包与伪造 Google Play 更新页面遮掩，现场重组 Split-APK 双向投递门罗币等挖矿模块或滥用 `AccessibilityService` 的 `BTMOB RAT` 全权远控木马）
* **活跃时间与地区**：关联载荷历史追溯至 `2024 年 2 月`（首次发现源自 `SpySolr` 的 `BTMOB RAT`）及 `2025 年 10 月`（印度 RTO 交通违章钓鱼活动），Cyble Research and Intelligence Labs (CRIL) 于 `2026 年 4 月`披露近一个月内激增的全球模块化传播态势 · 覆盖 **亚洲（含印度定向窃密活动）、欧洲与拉丁美洲（LATAM）** · 过去一个月在野共观测 **1,500+（图 1 统计精确显示 `1,689` 个）** 样本，超过 **50%** 呈极低检出率（其中 **668** 个样本仅获 `3` 家引擎检出、**281** 个仅 `2` 家、**3** 个仅 `1` 家）；共披露 **15** 个钓鱼分发链接（印度窃密线 `9` 个、`BTMOB RAT` 线 `6` 个）
* **涉事软件与样本**：
  * **恶意家族**：`MiningDropper`（亦称 `BeatBanker`）三阶段模块化投放框架；双路终局载荷为 `BTMOB RAT`（衍生自 `SpySolr`）与加密货币静默挖矿模块
  * **伪装应用与钓鱼题材**：篡改开源手电/照明 Android 项目 **`LumoLight`**（原始入口类 `com.bitmavrick.lumolight.LumolightApp`）并在二阶段弹出**高仿 Google Play 更新界面**；印度窃密集群仿冒 **RTO 交通违章电子罚单（Getchallan）**、银行（**ICICI**、**SBI**、**HDFC**）与电信运营商（**Jio** 免费充值）；欧亚拉美集群仿冒解约退订、看房相册、流媒体与 2026 日程助手（`Free Secure - Annulation.apk`、`AGENDA2026.apk`、`PlutoTv.apk`、`TecnoCasaFotosPiso.apk`、`signed.apk`、`o6pxvp.apk`）
  * **钓鱼分发域名与 URL（15 个）**：
    * 印度窃密活动（9 个）：`hxxps://cardcpp[.]online/imobile.apk`、`hxxps://hamzaansari1612-ux[.]github.io/ICICI00/imobile.apk`、`hxxps://getchaiian[.]short.gy/Getchallan0176`、`hxxps://raw.githubusercontent[.]com/singhsonali3021-pixel/my-apk/main/ICICI%20BANK%20CREDIT%20CARD.apk`、`hxxps://cardhelp[.]live/SBICreditCard.apk`、`hxxps://downloadhdfcapp[.]pythonanywhere.com/download/latest.apk`、`hxxps://protectcc[.]online/imobile.apk`、`hxxps://dkfootwearstore[.]shop/Jio%20Free%20Recharge.apk`、`hxxps://www.icicimanagecards[.]online/iMobile%20Lite.apk`
    * BTMOB RAT 活动（6 个）：`hxxps://free-secure[.]com/Free%20Secure%20-%20Annulation[.]apk`、`hxxps://www[.]kavoutai[.]com/signed[.]apk`、`hxxps://litter[.]catbox[.]moe/o6pxvp[.]apk`、`hxxps://tv-pluto[.]vercel[.]app/PlutoTv[.]apk`、`hxxps://www[.]dl[.]dropboxusercontent[.]com/scl/fi/r9d5y9ch1k7dwvw6l36rj/TecnoCasaFotosPiso[.]apk?rlkey=z6n2qvft8v3nzm66fgy6acwcx`、`hxxps://googleeplaaystore[.]pages[.]dev/assets/AGENDA2026[.]apk`
  * **高危权限与通信机制**：最终 `BTMOB RAT` 诱导开启 Android **`AccessibilityService`（无障碍服务）** 实现自动解锁屏幕、模拟点击及自动授出其他权限，同时借 **WebSocket C2** 实时回传屏幕与环境录音并实施 WebView 注入窃密
  * **核心分析样本 SHA-256**：`Free Secure - Annulation.apk` -> `58a94f889547db8b2327a62e03fb2cce3bda716278d645ee8094178ecda2e9e6`（无本地下载实样）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒政务、银行与流媒体钓鱼页诱导侧载篡改版 LumoLight

* **行为序列与强迫交互**：
  1. **定向钓鱼引流**：攻击者依托短信钓鱼（Smishing）、社交媒体贴文与高仿网站（如伪仿 Google Play 的 `googleeplaaystore[.]pages[.]dev`、仿冒印度交通罚单的 `getchaiian[.]short.gy`、假银行与假解约页 `free-secure[.]com`）诱使受害者脱离正规应用商店直接下载独立 APK。
  2. **低检出率突破安装防线**：由于 `MiningDropper` 将真实木马 DEX 拆分加密埋藏于多层原生与资产碎片中，在野监测的 `1,689` 个样本里有超过半数仅被 `1–3` 家安全软件检出（`668` 个为 3 检出、`281` 个为 2 检出、`3` 个仅 1 检出），成功绕过大量终端静态扫描告警。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼落地页及诱饵安装包命名文案（原文披露）】**
> * 印度定向诱饵命名：`"ICICI BANK CREDIT CARD.apk"`、`"SBICreditCard.apk"`、`"iMobile Lite.apk"`、`"Jio Free Recharge.apk"`、`"Getchallan0176"`（交通罚单查询）
> * 欧亚拉美方向诱饵命名：`"Free Secure - Annulation.apk"`、`"AGENDA2026.apk"`、`"PlutoTv.apk"`、`"TecnoCasaFotosPiso.apk"`

![阶段 1 实景（报告原图）：Cyble 统计 1,689 个 MiningDropper 样本安全引擎检出数分布，超半数位于 1–3 检出低报区间](../../../../assets/report_screenshots/p1_perm/cyble-com-960bffdb9b_4947a9cc.png)

#### 阶段 2：原生反仿真校验、多层密钥解密与“假 Google Play 更新”遮掩

* **行为序列与强迫交互**：
  1. **初始原生阶段（`librequisitionerastomous.so`）**：受害者安装启动篡改版开源应用 `LumoLight`（`com.bitmavrick.lumolight.LumolightApp`）后，`onCreate()` 立即调用 `ParatitlaIsogriv.ceroplasticsUraniums(this)` 载入原生库 `librequisitionerastomous.so`。原生库在运行时通过 XOR 解密字符串，检查平台特征、系统架构与设备型号；若发现模拟器或已 Root 环境即主动中止执行，否则以硬编码长 XOR 密钥解密 `assets/x7bozjy2pg4ckfhn` 得到一阶段 DEX，再由 `DexClassLoader` 动态加载调用 `com.example.virusscanbypassbootstrapper.DexLoader`。
  2. **一阶段引导与文件名派生解密**：`DexLoader` 内 `loadDex()` 方法定位 `assets/4ozvcznaamqmioqf/sorxbqp8`，以文件名 `sorxbqp8` 的 `SHA-1` 哈希前 `16` 字节动态生成 AES 密钥完成解密，并再次动态加载出二阶段 DEX（主类 `com.qnez.sarcilistranscendingly.App`）。
  3. **假冒 Google Play 更新界面诱骗**：二阶段作为面向受害者的核心社工交互层，在屏幕上主动弹出**假冒 Google Play 更新活动界面（Fake Google Play Update activity）**，向受害者谎称设备正执行常规组件升级或服务修复，诱导用户保持耐心并配合批准后续即将拉起的载荷安装流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 二阶段界面向受害者呈现高仿 Google Play 更新提示界面（`"presents a fake Google Play update interface that deceives the user into believing a legitimate update or service repair is underway"`），使受害者误认为正在执行官方应用更新或组件修复。

![阶段 2 实景（报告原图）：反编译展示 LumolightApp 在 onCreate 中调用 ParatitlaIsogriv 加载原生库 librequisitionerastomous.so 及 XOR 字符串运行期解密循环](../../../../assets/report_screenshots/p1_perm/cyble-com-960bffdb9b_ae712a37.png)

#### 阶段 3：三阶段 Split-APK 重组拆盾与状态机双分支调度

* **行为序列与强迫交互**：
  1. **解包三阶段分包安装器**：二阶段加载 `com.qnez.sarcilistranscendingly.App` 读取资产 `jajmanpongids`，以文件名拼接后缀 `"1"`（`jajmanpongids1`）的 `SHA-1` 前 `16` 字节为 AES 密钥，解密释出压缩包 `jajmanpongids.zip`，内含带 ARM 原生库及 XOR 混淆的三阶段分包安装器 DEX `enchantmentcrosses`。
  2. **配置解密与状态驱动切换**：二阶段同步以 `SHA-1(文件名 + "1")[:16]` 规律分别解密矿工分支配置 `norweyanlinkediting` 与用户远控分支配置 `udela`；状态机默认首先尝试启动挖矿模块，并在完成或异常后切入用户指定的远控分支载荷。
  3. **拆分碎片现场合并重构 Split-APK**：在 `udela` 远控路径下，三阶段安装器依据配置将 `assets` 内三枚高熵碎片 `transnaturationsaxhorn`、`mischanterperilling` 与 `unwieldlyostearthritis` 本地 AES 解密后合并重组为完整的 **`BTMOB RAT`** APK（挖矿路径则解密单文件 `bilbopseudomelanosis` 还原独立挖矿 APK），借二阶段建立的假更新语境在端侧拉起最终恶意包安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段安装界面具体逐字文字（整体承接阶段 2 假 Google Play 更新语境诱导用户放行组件安装）。

![阶段 3 实景（报告原图）：MiningDropper 从钓鱼站点安装、模拟器检测、逐层 XOR/AES 解密到 Split-APK 双分支载荷重组完整攻击流程](../../../../assets/report_screenshots/p1_perm/cyble-com-960bffdb9b_5649f1a0.png)

#### 阶段 4：诱授无障碍服务全权接管、WebSocket 实时控屏与静默挖矿

* **行为序列与强迫交互**：
  1. **分支 A（`BTMOB RAT` 全权控制与金融盗刷）**：重组落地的 `BTMOB RAT` 运行后诱导受害者开启 Android **`AccessibilityService`（无障碍服务）** 权限；一旦获权，木马即可自动解锁手机、模拟点击屏幕并自行批准附加高危权限，同时利用 WebView 注入钓鱼层与键盘记录窃取银行及金融登录凭据，并建立 **WebSocket C2** 长连接供攻击者实时监视屏幕、管理文件、秘密录音及下发远控命令。
  2. **分支 B（静默加密货币挖矿）**：当命中挖矿分支配置时，重组的独立矿工包在后台持续占用移动 SoC 算力进行静默挖矿变现。
* **真实诱骗原话 / 界面文案**：原文未披露 `BTMOB RAT` 诱导开启无障碍或 WebView 注入页面的具体逐字话术。

---

### 真实样本静态逆向与代码对抗特征

* **逐层载荷名称与文件名派生密钥规律**：
  * **初始原生阶段**：`com.bitmavrick.lumolight.LumolightApp` -> `ParatitlaIsogriv.ceroplasticsUraniums()` -> `librequisitionerastomous.so` -> 硬编码长 XOR 密钥解密 `assets/x7bozjy2pg4ckfhn`。
  * **一阶段引导器**：`com.example.virusscanbypassbootstrapper.DexLoader.loadDex()` -> 使用 `SHA-1("sorxbqp8")[:16]` 作为 AES 密钥解密 `assets/4ozvcznaamqmioqf/sorxbqp8`。
  * **二阶段与三阶段拆分**：`com.qnez.sarcilistranscendingly.App` -> 使用 `SHA-1(filename + "1")[:16]` 解密 `jajmanpongids` 得 `jajmanpongids.zip`（含 `enchantmentcrosses` DEX 与 ARM `.so`），按同一派生规则解密 `udela`、`norweyanlinkediting` 及终局 Split 碎片。
* **解密后双路控制配置 JSON 实样**：
  * **远控分支配置（`udela` -> `BTMOB RAT`）**：
    ```json
    {"isRemoteControl": true, "isTestKeyEnabled": false, "splits": ["transnaturationsaxhorn", "mischanterperilling", "unwieldlyostearthritis"], "subscriptionEndMillis": 1777220616438, "messageAuthenticationCode": "HaZRwGj6UZDpqKSf43o/Cg==", "simpleInstaller": "deprecated"}
    ```
  * **挖矿分支配置（`norweyanlinkediting` -> 独立矿工 APK）**：
    ```json
    {"isRemoteControl": false, "isTestKeyEnabled": false, "splits": ["bilbopseudomelanosis"], "subscriptionEndMillis": 4611686018427387903, "messageAuthenticationCode": "eVAmHju3UqrVWR56gOMaUQ==", "simpleInstaller": "deprecated"}
    ```
* **行为类别与端侧检测焦点**：整体攻击集中体现初始钓鱼访问、原生反仿真与加密动态执行规避等核心特征；因真实 AES 密钥未硬编码而需依文件名现场重构且最终远控包拆分为多块碎片，端侧静态查杀极易漏报，防御层需重点监测非商店应用读取高熵 `assets` 后通过分包安装会话写入并拉起含 `AccessibilityService` 声明的新建 APK。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MiningDropper: A Global Modular 3-Stage Split-APK Android Campaign Delivering BTMOB RAT - Cyble](https://cyble.com/blog/miningdropper-global-modular-android-malware)
