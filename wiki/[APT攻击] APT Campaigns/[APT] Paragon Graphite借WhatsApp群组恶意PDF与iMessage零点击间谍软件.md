# [APT] Paragon Graphite借WhatsApp群组恶意PDF与iMessage零点击间谍软件

* **攻击类型**：商业雇佣兵间谍软件（Mercenary Spyware） · iMessage 零点击漏洞利用（`CVE-2025-43200`）与 WhatsApp 跨平台定向监控攻击
* **活跃时间与地区**：2024 年 12 月 – 2025 年 6 月（取证确认感染时间集中在 2024 年 12 月 22 日至 2025 年 2 月初；2025 年 1 月 WhatsApp 发出预警通知，2025 年 4 月 29 日苹果向受害者发出威胁通知，2025 年 6 月 Citizen Lab 发布首次 iOS 取证确认报告） · 欧洲（含意大利）及全球多国；基础设施测绘另识别出疑似分布于澳大利亚、加拿大（含与安大略省警察局 Ontario Provincial Police 的潜在关联）、塞浦路斯、丹麦、以色列与新加坡的操作节点 · 报告详述至少 5 名明确或疑似 Paragon 目标（含 3 名欧洲记者：匿名欧洲知名记者、意大利 Fanpage.it 那不勒斯分社负责人 Ciro Pellegrino、Fanpage.it 编辑 Francesco Cancellato，以及 2 名意大利活动人士 Luca Casarini、Giuseppe “Beppe” Caccia；另提及 2 名与该案簇群关联的待查目标 David Yambio 与神父 Mattia Ferrari）；原档案另记述 WhatsApp 端波及全球 20 余国约 90 名用户
* **涉事软件与样本**：Paragon Solutions（2019 年成立于以色列）研发的商业间谍软件 **Graphite**；攻击载体涵盖 iMessage 账号（报告脱敏代号 `ATTACKER1`）及 WhatsApp 载荷投递（原档案记述借 WhatsApp 群组投递特制恶意 PDF）；利用 iOS 零日漏洞 `CVE-2025-43200`（实测攻破 `iOS 18.2.1`，苹果于 `iOS 18.3.1` 修复）；Android 端取证特征标识 `BIGPRETZEL`（关联目标 David Yambio 终端检出 `SMALLPRETZEL`）；iOS 端关联 C2 服务器 `https://46.183.184[.]91/`（疑似租用自 VPS 服务商 EDIS Global，匹配 `Fingerprint P1`，至少持续在线至 2025 年 4 月 12 日；Censys 扫描显示 443/TCP 运行 `nginx` 返回 `403 Forbidden`，Body Hash `sha1:4d7b3cb41e90618358d0ee066c45c76227a13747`，TLSv1.3 `TLS_CHACHA20_POLY1305_SHA256`，证书指纹 `4cd70d9244e64f8aa8b6823e1adf3e446b2e2e766d8f423c8660c8681fb58545`，Subject 为 `O=air.11game, CN=global.service`，Issuer 为 `O=network39managment, CN=greenad`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标选定与多平台投递接触（iMessage / WhatsApp）

* **行为序列与强迫交互**：
  1. 按照商业间谍软件行业惯例，Paragon 的不同运营客户均配属独立基础设施与专属投递账号。同一 Paragon 运营方锁定多名欧洲记者与公民社会人士为监控目标，其中包括：
     - **Case 1（匿名欧洲知名记者）**：于 2025 年 1 月至 2 月初遭定向攻击；
     - **Case 2（Ciro Pellegrino）**：意大利新闻媒体 Fanpage.it 那不勒斯分社负责人；
     - **Fanpage.it 集群及关联目标**：Fanpage.it 编辑 Francesco Cancellato，以及意大利公民社会人士 Luca Casarini 与 Giuseppe “Beppe” Caccia。
  2. 在 iOS 端，攻击者通过报告中匿名代号为 `ATTACKER1` 的同一 iMessage 账号，分别向 Case 1 记者与 Ciro Pellegrino 的 iPhone 发起零点击消息推送接触。
  3. 在 Android 端，攻击者通过 WhatsApp 向目标发起投递（原档案记述通过将目标拉入 WhatsApp 群组并发送特制恶意 PDF 载荷触发入侵）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（iMessage 零点击推送旨在实现完全静默投递，不对目标展示可见对话或交互提示）。

#### 阶段 2：静默触发零点击漏洞并向通讯应用注入载荷

* **行为序列与强迫交互**：
  1. 运行 `iOS 18.2.1` 的目标设备在无需受害者点击任何链接或打开附件的情况下，于后台解析来自 `ATTACKER1` 账号的恶意 iMessage 消息并触发零日漏洞 `CVE-2025-43200`，实现远程代码执行（苹果后续确认于 `iOS 18.3.1` 缓解该漏洞）。
  2. 整个零点击感染过程对受害者完全不可见，设备界面无异常弹窗、报错或诱导确认提示。
  3. 在 Android 端，Citizen Lab 对多名收到 WhatsApp 警告通知的受害设备开展取证（2025 年 3 月致 Paragon 问询函披露），发现明确的证据表明 Graphite 间谍软件已被加载进 WhatsApp 进程以及设备上的其他应用中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：连接专属 C2 基础设施并主动清除感染日志痕迹

* **行为序列与强迫交互**：
  1. 在 Case 1 记者的设备日志中，研究人员发现手机在 2025 年 1 月至 2 月初（与 `ATTACKER1` iMessage 账号出现的时间窗口吻合）向服务器 `https://46.183.184[.]91/` 发起了一系列网络请求。
  2. 该服务器租用自 EDIS Global，与 Citizen Lab 公开归因于 Paragon Graphite 的网络指纹 `Fingerprint P1` 高度匹配，并至少持续运行至 2025 年 4 月 12 日。在公网扫描特征上，其 443 端口对外以 `nginx` 返回 `403 Forbidden` 屏蔽主动探测，并配置伪装 TLS 证书（Subject：`O=air.11game, CN=global.service`；Issuer：`O=network39managment, CN=greenad`）。
  3. 报告指出，Paragon 会主动尝试删除设备上的感染痕迹，加之 Android 系统日志记录具有偶发性，导致部分已被锁定的目标（如 Francesco Cancellato 的 Android 设备）未必能保留完整取证痕迹；而 Luca Casarini（2024-12-22 至 2025-01-31 间 7 个日期）与 Giuseppe Caccia（2024-12-23）的 Android 设备上均成功检出了 `BIGPRETZEL` 特征指标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：Censys 扫描显示 Paragon Graphite 关联 C2 服务器 46.183.184.91 的 HTTPS 403 响应及伪装 TLS 证书指纹详情](../assets/report_screenshots/p5_apt/citizenlab-ca-845360eb24_b3cfddbe.png)

#### 阶段 4：端侧持续监控窃密与多方威胁预警披露

* **行为序列与强迫交互**：
  1. Graphite 载荷在 WhatsApp 及其他宿主应用上下文中持续驻留并回传隐私数据，使攻击者在端侧获得读取加密聊天记录与设备数据的能力。
  2. 2025 年 1 月，WhatsApp 率先向 Francesco Cancellato、Luca Casarini 与 Giuseppe Caccia 等目标发送安全通知，告知其遭到 Paragon 间谍软件锁定。
  3. 2025 年 4 月 29 日，苹果公司向包括 Case 1 记者与 Ciro Pellegrino 在内的一批 iOS 用户推送高级间谍软件威胁通知，进而促成 Citizen Lab 对两台 iPhone 完成了针对 Paragon Graphite 的首次 iOS 公开取证归因。
  4. 2025 年 6 月 5 日，意大利议会情报安全委员会（COPASIR）发布调查报告，承认意大利政府曾对 Luca Casarini 与 Giuseppe Caccia 部署 Paragon Graphite 间谍软件，但称未能确认针对记者 Francesco Cancellato 的攻击实施方。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Graphite Caught: First Forensic Confirmation of Paragon's iOS Mercenary Spyware - The Citizen Lab](https://citizenlab.ca/research/first-forensic-confirmation-of-paragons-ios-mercenary-spyware-finds-journalists-targeted)
  * [Citizen Lab Letter to Paragon (March 2025, PDF)](https://citizenlab.ca/wp-content/uploads/2025/03/CL-Letter-to-Paragon-for-Comment_Redacted.pdf)
