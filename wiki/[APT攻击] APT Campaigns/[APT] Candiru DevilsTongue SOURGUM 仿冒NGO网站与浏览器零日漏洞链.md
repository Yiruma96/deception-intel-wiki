# [APT] Candiru DevilsTongue SOURGUM 仿冒NGO网站与浏览器零日漏洞链

* **攻击类型**：商业雇佣间谍软件（Mercenary Spyware） · 仿冒机构定向钓鱼 / 水坑攻击与「AdFection」定向广告零点击漏洞利用链
* **活跃时间与地区**：2020年–2026年10月（2021年7月首次公开披露，2022–2025年持续演进并转向广告生态投毒，2026年10月被多方协同披露与封堵） · 全球多国及中东、欧洲地区（涵盖乌克兰、也门、西班牙加泰罗尼亚、沙特、欧洲议会及半岛电视台等；10国至少 100 名记者/政客/异见人士与活动家早期受害，2024–2025年半岛电视台至少 45 台设备遭定向攻击；2026年3–6月 Discover-Tech 竞价广告触达 161 国的 75,373 款移动应用与 120,768 个网站，累计记录 3,637,213 名“符合条件用户”）
* **涉事软件与样本**：
  * **威胁实体与平台**：Candiru（又名 Saito Tech、SOURGUM、Carmel Tsunami，2024年12月更名为 Integrity Labs）、广告桥梁平台 Discover-Tech（Controlium、MyDSP、Banner Tester、Mini Platform C）
  * **仿冒诱饵与载体**：750 余个仿冒公民社会组织/媒体域名（含国际特赦组织 Amnesty International）、仿冒西班牙政府 COVID 通知邮件、伪造 Facebook/Instagram 测试账号（约 130 个）、新闻网站与 Android/iOS 应用内广告位（伪冒 AliExpress/Ugreen“SALE”促销素材及关联应用 Akedo、MyIPInfo、RemindMeWhere 等）
  * **核心域名与 C2**：Controlium/Discover-Tech 基础设施（`controlium[.]net`、`powerium[.]net`、`volasim[.]com`、`discover-tech[.]io`、`mtrtb[.]com`、`myweb3id[.]io`、`myipinfo[.]io`、`tracookiepixel[.]xyz`；NOAS 节点 `noas.mtrtb[.]com/getAd`、`infinoas.mtrtb[.]com/getAd`、`ppv2.mtrtb[.]com/getAd`、`pqv2.mtrtb[.]com/getAd`）；Candiru 验证器域名 305 个（含 `keyadapter[.]com`、`sharethere[.]net`、`sincereaccertain[.]com`）；Candiru C2 域名（`fearevolve[.]com`、`insightenterprisells[.]com`、`jobmarcher[.]com`、`plasticbells[.]com`）
  * **利用漏洞与恶意样本**：Chrome 漏洞（CVE-2021-21166、CVE-2021-30551、CVE-2022-2294）、Microsoft Office 漏洞（CVE-2021-33742）、Windows 提权漏洞（CVE-2021-31979、CVE-2021-33771）；Candiru Windows DLL 样本 SHA-256：`255869de85e2a171993fc5eb8a556d873a1b8966e040f6f55926f2fa2d595cc8`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：身份伪装、基础设施构建与广告生态画像（Reconnaissance & Infrastructure Setup）

* **行为序列与强迫交互**：
  1. **早中期仿冒与水坑布局（2020–2022年）**：Candiru 注册并维护超过 750 个高仿民间组织、媒体机构与人权团体（如国际特赦组织）的域名，并在中东（重点针对也门）网站植入水坑载荷，同时创建约 130 个 Facebook 与 Instagram 账号用于内部测试投毒链接。
  2. **后期广告生态桥接（2022–2026年）**：Candiru（后更名为 Integrity Labs）依托以色列广告技术公司 Discover-Tech 搭建跨平台投送管道。Discover-Tech 自 2020 年起先后进入 Google 认证外部供应商与 IAB Europe 透明度与同意框架（TCF）全球供应商名单，接入 Google、Yandex、Beeswax、Vungle（Liftoff）、Eskimi 与 Sunteng 等实时竞价（RTB）广告交易平台。
  3. **跨平台指纹与身份同步**：Discover-Tech 通过 `events.myweb3id[.]io` 与 `tracookiepixel[.]xyz` 在海量网页后台与 Yandex、Beeswax、Xandr 同步用户 Cookie ID，并结合移动应用中的移动广告标识符（MAID）、设备特征与 IPv6 地址，在 Controlium 控制面板的“Targeting Config / cTargeting”模块中按目标清单精确圈定受众分段。
* **真实诱骗原话 / 界面文案**：

> **【Integrity Labs（Candiru 更名后官网）门户文案】**
> * `"Exquisite capability. Access by trusted referral only"`（“卓越能力，仅限受信任推荐访问”）
>
> **【原文转述话术（早期社工与欧盟合规弹窗滥用）】**
> * 2022年针对西班牙加泰罗尼亚公民社会及高校网络的行动中，攻击者发送冒充西班牙政府 COVID 官方通知的电子邮件。
> * 2020–2026年间，Discover-Tech 借助 IAB Europe 批准清单，向欧洲网页及应用用户弹出符合 GDPR 形式的“同意”请求界面，若用户点击“同意”，即被视为授权其处理并同步个人跟踪标识符。

![阶段 1 实景（报告原图）：在线广告实时竞价与第三方追踪代码协同投送架构图](../assets/report_screenshots/p5_apt/citizenlab-ca-3ce9f7ea5d_8b46e2f0.png)

![阶段 1 实景（报告原图）：Candiru 更名后实体 Integrity Labs 官网页面截图](../assets/report_screenshots/p5_apt/citizenlab-ca-3ce9f7ea5d_89464c7d.png)

![阶段 1 实景（报告原图）：Discover-Tech 桥接雇佣间谍软件厂商与主流数字广告生态关系图](../assets/report_screenshots/p5_apt/citizenlab-ca-3ce9f7ea5d_97790bac.png)

#### 阶段 2：定向诱饵投递与零点击“受控广告”渲染（Delivery & Zero-Click Trigger）

* **行为序列与强迫交互**：
  1. **直接链接/文档投递**：针对特定个人或机构（如欧洲议会议员、记者或加泰罗尼亚学者），发送带有仿冒机构链接或恶意 Office 文档的鱼叉邮件，诱使受害者点击或打开文档。
  2. **AdFection 零点击广告投毒（2024–2026年）**：当目标人物（如半岛电视台员工）正常浏览新闻网页（如 Yahoo、CBC、NBC News 等）或使用常见移动应用（如 MX Player、Viber、Truecaller、Sudoku 等）时，Discover-Tech 的 MyDSP 或外部 DSP 赢得该展示位的 RTB 竞价，将伪装为“AliExpress / Ugreen SALE”等通用商品促销的“受控广告”推送至目标终端（部分广告直接在后台静默渲染，无需用户任何点击）。
  3. **NOAS 按需回传脚本**：广告内嵌的 `<script>` 标签自动向 Discover-Tech 的 NOAS（`getAd`）服务器回传用户 Cookie ID / MAID 与源 IP。若非选定目标，服务器仅返回 0 字节响应以规避自动化安全扫描器检测；一旦命中目标清单，服务器即动态下发单次有效的恶意脚本（如创建 1×1 像素隐藏 `iframe`）。
* **真实诱骗原话 / 界面文案**：

> **【Controlium 广告素材与受控接口文案】**
> * 伪装促销广告横幅图面标语：`"SALE"`（以 AliExpress 与 Ugreen 电子产品图片作为通用广告封面）
> * Controlium `/jsConfig` 受限接口返回提示：`'ONLY DEKEL IS ALLOWED!!!'`（“仅允许 DEKEL 访问！！！”）

#### 阶段 3：目标核验、沙箱逃逸与浏览器/内核漏洞链执行（Validation & Exploitation）

* **行为序列与强迫交互**：
  1. **OpSec 交接与环境核验**：Discover-Tech 通过隐藏 `iframe` 将受害者重定向至 Candiru 验证器（Validator）域名，并在 URL 参数（`?q=` 或 `?qq=`）中附带 AES-256 加密的目标 IP、时间戳、User-Agent 与广告 ID（Ad-ID）。
  2. **目标一致性校验**：Candiru 验证器解密参数并比对来访连接 IP 与广告曝光 IP，确认链路未被安全研究人员替换或转入分析沙箱后，再投送下一阶段漏洞载荷。
  3. **多级漏洞链突破**：在浏览器或 Office 进程中触发前端内存破坏或 WebRTC/脚本漏洞（如历史记录中的 Chrome CVE-2021-21166 / CVE-2021-30551 / CVE-2022-2294 或 Office CVE-2021-33742），随后联动 Windows 内核提权漏洞（如 CVE-2021-31979、CVE-2021-33771）突破沙箱限制并释放 DevilsTongue 载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（此阶段在后台静默触发浏览器/文档渲染与验证器交互，无前端社工对话）。

#### 阶段 4：隐蔽驻留与情报窃取回传（Persistence & Exfiltration）

* **行为序列与强迫交互**：
  1. **持久化驻留**：木马在受损 Windows 设备上利用 COM 劫持（COM Hijacking）加载恶意 DLL，确保持久化驻留（仅在不同版本间更换所劫持的合法 DLL 对象）。
  2. **连通性探测**：样本首先尝试访问硬编码的常规域名列表（`http://www.google.com` 与 `http://www.microsoft.com`）以确认网络出口可用性。
  3. **C2 通信与窃密**：随后与硬编码的 Candiru C2 服务器（如 `fearevolve[.]com`、`jobmarcher[.]com` 等）建立通信，执行指令回传本地凭证、即时通讯记录及敏感文档（如 2024–2025年半岛电视台 45 台受攻击设备日志所体现的“广告曝光 → 验证器校验 → C2 回连”时间特征链）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **NOAS 条件式投递与对抗检测（Ad Verification Evasion）**：
  * 广告载体仅包含指向 `noas.mtrtb[.]com/getAd` 等端点的 `<script>` 引用，通过“源 IP + 设备/浏览器标识符”严格鉴权；针对非目标或安全扫描沙箱仅返回 0 字节空响应或一次性销毁响应，规避上游广告交易平台与第三方反恶意广告检测。
  * 通过 `Ad URL OpSec` 机制（V1/V2 使用 AES-256 对 `<IP>|<Timestamp>|<User-Agent>|<Ad-ID>` 进行加密并经 `?q=` / `?qq=` 传递，V3 演进为每用户独立密钥与自定义参数名 `impid`），防止中间人截取或重放漏洞链接。
* **Controlium 鉴权实现缺陷（逆向前端发现）**：
  * 前端代码位于登录页且集成了 Auth0，但后端鉴权未验证 Auth0 签名的 JWT，而是直接将仅含用户基础元数据的 `user` 对象用平台公开密钥加密后作为令牌传递（正确 JWT 验证逻辑在源代码中被注释）。
* **Candiru Windows DLL 样本特征（`255869de85e2a171993fc5eb8a556d873a1b8966e040f6f55926f2fa2d595cc8`）**：
  * **字符串混淆**：采用 48 字节循环异或（Repeating XOR）加密配置与敏感字符串，并在密文末尾嵌入不参与解密的“哑元空终止符（dummy null-terminator）”，仅用于在内存中精确分配解码缓冲区长度。
  * **网络与基础设施指纹**：Censys 扫描识别出两类特征 HTTP 响应头指纹——验证器节点（`Fingerprint V1`，Apache 服务特定响应头序列）与 C2 节点（`Fingerprint C1`，Nginx 服务 `Connection: keep-alive` 与小写 `server: nginx` 头组合）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Citizen Lab: Candiru / SOURGUM Spyware Pipeline](https://citizenlab.ca/research/how-discover-tech-turned-targeted-ads-into-a-pipeline-for-spyware)
