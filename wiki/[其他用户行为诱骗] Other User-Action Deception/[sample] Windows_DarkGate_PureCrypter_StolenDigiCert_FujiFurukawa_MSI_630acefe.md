# [sample] Windows DarkGate / PureCrypter 盗用越南富士古河工程 DigiCert 代码签名 6.72MB MSI 实样（630acefe）

* **攻击类型**：其他用户行为诱骗 · 盗用企业有效代码签名 MSI 安装包投递（初始访问 / 防御规避）
* **活跃时间与地区**：2024-11-20 首次捕获（MalwareBazaar 归档） · 面向 Windows 企业桌面终端用户；具体受害地区、感染量与涉案金额未披露
* **涉事软件与样本**：
  * **伪装安装包与签名主体**：原档案记录交付文件名 `740d3a.msi`（OLE/CFB 复合文档，实测体积 `6,722,560` 字节即约 `6.72 MB`）；本地字节内嵌签名链包含 `FUJI FURUKAWA E&C (VIETNAM) CO.,LTD` 与 `DigiCert Inc`（原档案记录证书链为 `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1`）
  * **恶意家族与边界说明**：情报归属 `DarkGate` / `PureCrypter` / `AsyncRAT`；原档案记录 C2 为 `167[.]114[.]47[.]186` 与 `api[.]ewfiles[.]net`，本地 MSI 属高熵封装复合文档，静态字节中仅见泛化 API 痕迹而未解出明文家族标识或 URL
  * **SHA-256**：`630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf`（MD5：`64a6cf00b80fe77c16f6da137dd7a9d1`；原始归档 ZIP SHA-256：`59bfbb120329b4a40cfd5cd8c7f701585057597198d6af5c48e4abb7f2758201`，MD5：`2da853c21077f56423e54fab1dc503a1`，`4,127,150` 字节）
  * **本地样本总库**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DarkGate_PureCrypter_630acefe136e_630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DarkGate_PureCrypter_630acefe136ea2e4.msi`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工投递与真实企业签名信任滥用

* **行为序列与强迫交互**：
  1. 攻击者通过企业协作聊天或钓鱼邮件投递携带真实 DigiCert 商业代码签名的安装包 `740d3a.msi`，借用工程企业 `FUJI FURUKAWA E&C (VIETNAM) CO.,LTD` 签名主体降低终端信誉拦截与用户戒心。
* **真实诱骗原话 / 界面文案**：

> **【MSI 安装包交付名称与代码签名主体字段（核验自原档案及本地实样签名字节）】**
> * `"740d3a.msi"`（交付文件名）
> * `"FUJI FURUKAWA E&C (VIETNAM) CO.,LTD"` / `"DigiCert Inc"`（被盗用的商业代码签名签署实体与签发机构标识）

#### 阶段 2：安装解包与多家族后台注入边界

* **行为序列与强迫交互**：
  1. 受害者确认安装后，`msiexec.exe` 解析约 `6.72 MB` 的不透明封装流并触发内存加载逻辑（情报关联 `PureCrypter` 解包注入 `DarkGate` / `AsyncRAT` 执行持久远控与凭据窃取）；该文件属无前端密码采集表单的后台安装投递形态。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **静态结构与对抗机制（核验自本地实样 `630acefe...msi`，`6,722,560` 字节）**：
  * **失陷企业签名掩护（防御规避 / 执行）**：文件魔数为标准 OLE 复合文档 `d0cf11e0a1b11ae1`，签名块携带实体工程企业证书信息与时间戳，借有效信任链规避仅依赖基础信誉白名单的检查，并将二阶段载荷压缩封装为高熵不透明二进制块。
* **防御缓解措施**：在安装校验环节引入证书吊销状态（CRL/OCSP）核查及“签名主体行业属性与分发来源一致性”校验，避免盲信商业 CA 白名单；在行为侧监控 `msiexec.exe` 派生异常子进程、内存注入及非常规外联行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原样本档案记录及本地落盘实样静态核验整理）。
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf/](https://bazaar.abuse.ch/sample/630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf/)（来源池：`live_malwarebazaar`）
  * **SHA-256**：`630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf`（MD5：`64a6cf00b80fe77c16f6da137dd7a9d1`；原始归档 ZIP SHA-256：`59bfbb120329b4a40cfd5cd8c7f701585057597198d6af5c48e4abb7f2758201`，MD5：`2da853c21077f56423e54fab1dc503a1`）
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/DarkGate_PureCrypter_630acefe136e_630acefe136ea2e4bb95211a214e4829d8cb59d4d948b09221e61acd278854bf.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/DarkGate_PureCrypter_630acefe136ea2e4.msi`
