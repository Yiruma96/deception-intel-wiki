# [事件] Unit 42剖析BadPack篡改APK文件头反分析手法（2024-07）：BianLian与Cerberus银行木马逃避静态扫描链

* **攻击类型**：Android 恶意封装与反静态分析 · APK/ZIP 文件头篡改（防御规避 / 执行）
* **活跃时间与地区**：2023 年 6 月至 2024 年 6 月监测窗口，2024 年 7 月 16 日披露 · 全球 Android 终端 · Advanced WildFire 共监测到约 9,200 份 BadPack APK 样本（2024 年 5 月单月峰值突破 2,300 份）；报告同时援引 Zimperium 统计超 3,000 份多技术免杀样本
* **涉事软件与样本**：采用 BadPack 技术的 Android 银行木马家族包括 `BianLian`、`Cerberus`、`TeaBot`（经 Google 核查未现身 Google Play，主要经第三方渠道侧载分发）；报告披露的代表性样本 SHA-256 哈希：`0003445778b525bcb9d86b1651af6760da7a8f54a1d001c355a5d3ad915c94cb`、`015bd2e799049f5e474b80cbbdcd592ce4e2dfbfae183bada86a9b6ec103e25e`、`131135a7c911bd45db8801ca336fc051246280c90ae5dafc33e68499d8514761`、`90c41e52f5ac57b8bd056313063acadc753d44fb97c45c2dc58d4972fe9f9f21`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：畸形 ZIP 头封装与银行木马免杀制备

* **行为序列与强迫交互**：
  1. `BianLian`、`Cerberus`、`TeaBot` 等 Android 银行木马运营者在打包 APK 时，刻意对归档内核心清单文件 `AndroidManifest.xml` 对应的 ZIP 头部字段实施非规范篡改，形成被称为 `BadPack` 的畸形安装包。
  2. 2023 年 6 月至 2024 年 6 月间，此类封装样本持续活跃并在 2024 年 5 月出现大规模激增，累计检出约 9,200 份。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：2023年6月至2024年6月 Advanced WildFire 监测到的 BadPack APK 月度检出趋势，2024年5月达到峰值](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--b225e11cc6_5d77d504.png)

#### 阶段 2：规避静态扫描管道与非官方渠道分发

* **行为序列与强迫交互**：
  1. 攻击者避开官方应用商店，通过第三方渠道诱导用户下载侧载畸形 APK。
  2. 当安全分析管线或逆向工具（`7-Zip`、`Apktool`、`jadx`、JDK `JAR`、`unzip`、`apksigner`）尝试提取 `AndroidManifest.xml` 或校验签名时，因严格遵循 ZIP 规范而抛出头部错误或不支持的压缩算法异常，导致静态解析与下游检测链中断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用 Android 运行时宽容解析完成安装与权限请求

* **行为序列与强迫交互**：
  1. 尽管安装包存在头部不一致，Android 系统运行时对 ZIP 规范校验相对宽松，在解析清单时仅依赖中央目录文件头并按容错回退逻辑读取数据，从而顺利完成 APK 安装与启动。
  2. 恶意应用落地后向用户请求与其伪装功能明显不符的高危权限（如报告警示的工具类应用越权索取设备敏感访问能力）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：银行木马载荷运行与后续攻击

* **行为序列与强迫交互**：
  1. 成功绕过前置静态分析并落地真机后，`BianLian`、`Cerberus`、`TeaBot` 等银行木马模块按各自既有逻辑接管终端敏感权限并开展金融窃密活动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **解析差异核心原理（Parser Differential）**：标准 APK 归档要求本地文件头（Local File Header）与中央目录文件头（Central Directory File Header）中的压缩方式、压缩后大小及未压缩大小保持一致。静态分析工具会同时严格校验两处头部，而 Android 框架提取 `AndroidManifest.xml` 时仅检查中央目录文件头：若压缩方式为 `DEFLATE` 则按压缩大小解压，否则统一视作未压缩（`STORE`）并直接读取未压缩大小字段。
* **三类抽象篡改模式**：
  1. 保留 `STORE` 压缩标识但写入错误的压缩大小字段，干扰严格解压器而系统直接采用未压缩大小。
  2. 载荷实际未压缩，但将压缩方式改为 `DEFLATE` 以外的任意非法值，触发系统默认回退至 `STORE` 读取。
  3. 载荷实际为 `DEFLATE` 压缩，仅篡改本地文件头中的压缩方式并保持中央目录头合法，令严格工具报错而系统正常解析。
* **主流工具失效与防御缓解**：`7-Zip`（Headers Error）、`Apktool`/`jadx`（Invalid CEN header）、`JAR`/`unzip`（unsupported compression method）及 `apksigner` 均无法直接解析受篡改清单；防御端应引入具备容错低层 ZIP 解析能力的工具（如 `apkInspector`）在扫描前识别并修复头部不一致，将畸形 ZIP 头本身视作高危静态特征，同时启用 Google Play Protect 并避免安装第三方来源应用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Beware of BadPack: One Weird Trick Being Used Against Android Devices - Palo Alto Networks Unit 42](https://unit42.paloaltonetworks.com/ja/apk-badpack-malware-tampered-headers)
