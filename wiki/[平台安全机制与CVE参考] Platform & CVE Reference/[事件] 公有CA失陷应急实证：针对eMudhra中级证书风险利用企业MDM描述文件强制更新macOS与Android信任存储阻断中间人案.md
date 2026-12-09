# [事件] 公有CA失陷应急实证：针对eMudhra中级证书风险利用企业MDM描述文件强制更新macOS与Android信任存储阻断中间人案

* **攻击类型**：证书信任链滥用 · 公有中级 CA 失陷风险与透明 HTTPS 中间人劫持
* **活跃时间与地区**：2026 年 10 月（AdGuard for Android v4.15.1 安全更新发布于 2026 年 10 月 21 日） · 全球 macOS、iOS 与 Android 企业及消费级终端生态 · 波及依赖系统默认根信任库或内置自定义证书存储（如 Java keystore、Python `certifi`、移动应用自打包信任链）的跨平台终端。
* **涉事软件与样本**：涉及风险的公有中级证书颁发机构 `eMudhra` 中级 CA 证书链；受影响的 macOS / Android 系统信任存储与应用内置证书锚点；应急阻断组件包括企业 MDM 信任存储配置描述文件（Trust Store Configuration Profile）以及 `AdGuard for Android` v4.15.1 本地 `VpnService` HTTPS 过滤黑名单。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：公有中级信任链暴露风险

* **行为序列与强迫交互**：
  1. 不同于攻击者诱导终端用户手动安装自签名恶意 Root CA 的传统路径，2026 年 10 月暴露的 `eMudhra` 中级证书颁发机构安全风险直接危及预置于操作系统及应用自定义证书包中的默认公有信任链。
  2. 一旦中级 CA 出现失陷或异常签发风险，攻击者即可利用问题信任链签发伪造域名 TLS 证书，全程无需触发终端证书安装弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：网络路径劫持与无告警 TLS 伪造

* **行为序列与强迫交互**：
  1. 在公共 Wi-Fi 劫持或 DNS 污染等中间人网络条件下，攻击者向 macOS 与 Android 受害终端出示由受影响中级 CA 链签发的伪造站点证书。
  2. 由于系统默认信任存储或应用内置证书库仍信任该中级 CA，终端 TLS 握手校验直接通过，浏览器与应用界面不呈现证书报错或红字风险提示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：透明中间人钓鱼与凭据窃取

* **行为序列与强迫交互**：
  1. 受害用户在缺乏安全告警的界面环境下照常访问目标服务并提交账号口令或业务数据，攻击者在透明 HTTPS 中间人链路中完成凭据钓鱼与会话窥探。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：企业 MDM 信任库覆盖与端侧黑名单应急处置

* **行为序列与强迫交互**：
  1. 针对系统更新滞后与跨平台应用自打包信任链的暴露窗口，Unit 42 应急响应指南提出由企业安全团队构建 MDM 信任存储配置描述文件，向全量 macOS 与移动终端批量下发以显式撤销（Distrust）涉事 `eMudhra` 中级 CA 的信任权限。
  2. 2026 年 10 月 21 日，`AdGuard for Android` 发布 v4.15.1 安全更新，在本地 `VpnService` HTTPS 过滤引擎中同步将涉事 `eMudhra` 证书加入黑名单，并结合严格 CRL/OCSP 与证书透明度（CT）校验阻断 TLS 验证绕过。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42 Interim Guidance: Deploying Emergency Trust Store Updates via MDM to Distrust Compromised eMudhra Intermediate CAs - Palo Alto Networks](https://unit42.paloaltonetworks.com/?search=unit+42+jobs)
  * [AdGuard for Android v4.15.1 Security Update Blacklisting Compromised eMudhra Certificates in Local VPN HTTPS Filtering](https://adguard.com/en/versions/android/release.html)
