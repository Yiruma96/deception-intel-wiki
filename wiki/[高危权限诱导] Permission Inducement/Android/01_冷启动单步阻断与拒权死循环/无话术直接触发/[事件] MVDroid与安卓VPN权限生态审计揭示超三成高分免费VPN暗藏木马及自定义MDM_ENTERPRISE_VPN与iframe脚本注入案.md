# [事件] MVDroid 与安卓 VPN 权限生态审计揭示超三成免费 VPN 暗藏木马及自定义 MDM_ENTERPRISE_VPN 与 iframe 脚本注入案

* **攻击类型**：高危权限诱导与网络流量中间人劫持（Android `BIND_VPN_SERVICE` 与厂商自定义企业 MDM VPN 权限滥用、高危非相关权限捆绑、隐藏追踪 SDK、明文隧道/IPv6/DNS 泄漏、HTTP `<iframe>`/JavaScript 脚本注入、电商流量劫持重定向及自签根证书 TLS 拦截）
* **活跃时间与地区**：
  * **IMC 2016 大规模生态审计**：2015 年 9 月历时 3 周从 Google Play 抓取 **1,488,811** 款应用，提取 **283** 款声明 VPN 权限的免费应用（130 款完全免费 + 153 款含应用内购的高级模式应用），并对其中 **150** 款（130 款免费 + 20 款高级）在澳大利亚 Data61/CSIRO 开展为期 3 个月、共 **5,340** 次人工实测；截至 2016 年 8 月 5 日已有 **49/283** 款从 Google Play 下架；论文于 2016-11 发布（全球 Google Play 市场）。
  * **MVDroid 与 APT 仿冒扩展研究**：2021 年 11 月历时 1 个月从 Google Play 与第三方站点采集 **1,300** 款 Android VPN APK 构建数据集（经 VirusTotal >70 款引擎检出 **121 款（9.3%）** 含恶意代码、1,179 款良性）；同时援引 `SideWinder`（2022 年 6 月报道）、`Sandstrike` 与 `Bahamut` 伪装 VPN 投递案；MVDroid 论文于 2023-04-03 在线发表。
  * **定量危害指标（IMC 2016 实证）**：**37%** 样本安装量超过 **50 万**次、**25%** 获 **4 星及以上**评分；**67%** 宣称提供传统隐私/安全/匿名/翻墙 VPN 服务，但 **82%** 请求访问短信、账户等敏感资源，**75%**（宣称隐私保护的免费 VPN 中）内嵌至少 1 个第三方追踪库（最高 **14** 个），**38%** 在 VirusTotal 至少有 1 项恶意检出（4% 样本 `AV-rank ≥ 5`，签名占比：**Adware 43%**、**Trojan 29%**、**Malvertising 17%**、**Riskware 6%**、**Spyware 5%**）；**18%**（免费 19%、高级 10%）使用**未加密**隧道；**84%** 泄漏 IPv6、**66%** 泄漏 DNS；**47%** 免费与 **55%** 高级 VPN 默认篡改 HTTP 流量；**4** 款 VPN 实施 TLS 拦截，**2** 款注入 `<iframe>` JS 脚本。
* **涉事软件与样本**：
  * **核心权限与系统接口**：Android 原生 `android.permission.BIND_VPN_SERVICE`、`KeyChain.createInstallIntent()`、`READ_SMS`、`SEND_SMS`、`RECEIVE_SMS`、`WRITE_SMS`、`GET_ACCOUNTS`、`USE_CREDENTIALS`、`MANAGE_ACCOUNTS`、`READ_LOGS`、`READ_CONTACTS`、`SYSTEM_ALERT_WINDOW`；厂商自定义企业 MDM VPN 权限：Cisco `com.cisco.anyconnect.vpn.android.MODIFY_VPN`、Juniper `com.juniper.permission.JUNIPER_VPN_ACCESS`、Samsung `android.permission.sec.MDM_VPN`、Samsung KNOX `android.permission.sec.MDM_ENTERPRISE_VPN`
  * **VirusTotal 高检出 VPN 应用（`AV-rank ≥ 5`，10 款）**：`OkVpn`（`yujia.okvpn`，4.2★，1K 安装，AV-rank 24，含广告木马与 `SYSTEM_ALERT_WINDOW`，后下架）、`EasyVpn`（`yujia.easyvpn`，4.0★，50K 安装，AV-rank 22，与 OkVpn 同开发者，含广告木马与 `SYSTEM_ALERT_WINDOW`，后下架）、`SuperVPN`（`com.SuperVPN_Q0102_21`，3.9★，10K 安装，AV-rank 13）、`Betternet`（`com.freevpnintouch`，4.3★，5M 安装，AV-rank 13，内嵌 **14** 个追踪库）、`CrossVpn`（`com.goodyes.vpn.cn`，4.2★，100K 安装，AV-rank 11）、`Archie VPN`（`com.lausny.archievpnfree.go`，4.3★，10K 安装，AV-rank 10）、`HatVPN`（`mobi.hatvpn`，4.0★，5K 安装，AV-rank 10）、`sFly Network Booster`（`com.cdnren.sfly`，4.3★，1K 安装，AV-rank 10，含间谍软件并索取 `READ_SMS`/`SEND_SMS`，后下架）、`One Click VPN`（`com.lausny.ocvpn`，4.3★，1M 安装，AV-rank 6）、`Fast Secure Payment`（`com.lausny.ocvpnaio.allpay`，4.1★，5K 安装，AV-rank 5）
  * **追踪库、差评聚合及特定行为点名应用**：`Flash Free VPN`（`net.flashsoft.flashvpn.activity`，与 Betternet 合计超 6M 安装，内嵌 **11** 个追踪库）、`SurfEasy`（`com.surfeasy`）与 `Ip-Shield VPN`（`com.ipshield.app`，集成 `NativeX`/`Appflood` 广告追踪）；≥50 万安装且同时被用户差评与 VirusTotal（`AV-Rank ≥ 1`）标记的 9 款应用：`EasyOvpn`（`com.easyovpn.easyovpn`，5M）、`VPN Free`（`com.couxin.GroxNetwork`，1M）、`Tigervpns`（`com.tigervpns.android`，1M，存在向失效域名 `maxhane.com` 与 `qudosteam.com` 的请求流）、`DNSet`（`com.dnset`，500K）、`CM Data Manager`（`com.cmcm.flowmonitor`，1M）、`Rocket VPN`（`com.liquidum.rocketvpn`，500K）、`Globus VPN`（`com.globus.vpn`，500K）、`Spotflux VPN`（`com.spotflux.android`，500K）、`CyberGhost`（`de.mobileconcepts.cyberghost`，500K）；`DroidVPN`（`com.aed.droidvpn`）与 `tigerVPN`（`com.tigeratwork.tigervpn`）申请 `READ_LOGS`；`Dr.Web Security Space`（`com.drweb.pro`）向 `drweb.com` 与 `<IP>.1lt.su` 建立侧信道流；`Hola Free VPN Proxy`（`org.hola`）采用社区 P2P 转发；`SideWinder` 钓鱼链接分发的仿冒 `Secure VPN`（`com.securedata.vpn`，冒充正版 `com.securevpn.securevpn`）
  * **JS 注入、电商重定向与 TLS 拦截涉事应用与域名**：`Hotspot Shield Free VPN Proxy`（`hotspotshield.android.vpn`，AnchorFree 出品，关联重定向域名 `anchorfree.us/rdr.php`、`anchorfree.us/contentdiscovery2` 及合作广告网络 `dpbolvw.net`/Conversant Media、`api.viglink.com`/Viglink）、`WiFi Protector VPN`（`com.wifiprotector.android`）；TLS 拦截 4 款应用：`Packet Capture`（`app.greyshirts.sslcapture`，CA：`Packet Capture`，100K 安装）、`DashVPN`（CA：`ActMobile`，100K 安装）、`DashNet`（`com.actmobile.dashnet`，CA：`ActMobile`，10K 安装）、`Exalinks Neopard`（`com.exalinks.neopard`，CA：`Exalinks Root`，10K 安装）；无关联本地下载样本与具体文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高分商店伪装上架、隐私匿名营销承诺与钓鱼仿冒分发

* **行为序列与强迫交互**：
  1. 在 Google Play 生态中，67% 声明 VPN 权限的应用在商店介绍中标榜提供传统 VPN 服务，包括增强在线隐私与安全、反监控或绕过审查与地区内容封锁（另涵盖 10% 企业 MDM、4% 流量优化器等）；其中 **37%** 应用安装量超过 50 万次、**25%** 获评 4 星及以上（如 `Betternet` 4.3★ 5M 安装、`One Click VPN` 4.3★ 1M 安装），形成强有力的应用商店口碑背书。
  2. IMC 研究人员人工核查 49 款百万级安装量 VPN 应用的 **4,593** 条 1–2 星低分差评发现，**30%** 抱怨集中在卡顿故障与耗电问题，仅有 **不足 1%** 的评论提及滥用权限（0.5%）、隐私担忧（0.3%）、安全担忧（0.4%）或恶意软件/欺诈举报（0.2%），表明绝大多数终端用户对 VPN 应用的真实风险缺乏感知。
  3. 除泛滥商业免费 VPN 外，APT 组织亦直接利用仿冒 VPN 实施定向投递：例如 `SideWinder` 通过钓鱼链接诱导用户从 Google Play 下载仿冒应用 `Secure VPN`（`com.securedata.vpn`），以冒充正版 `Secure VPN`（`com.securevpn.securevpn`）；MVDroid 研究亦点名 `Sandstrike` 与 `Bahamut` 伪造 VPN 窃密事件。
* **真实诱骗原话 / 界面文案**：

> **【商店/官网宣传文案（AnchorFree / HotspotShield 官网实录）】**
> * `"shielded connections, security, privacy enhancement for individuals and small businesses"`（为个人及小型企业提供受保护连接、安全与隐私增强）
> * `"ad-free browsing"`（无广告浏览环境）
>
> **【应用隐私政策/界面说明文案（Exalinks Neopard 与 ActMobile 披露原话）】**
> * `"perform mobile usage reviews for market studies"`（Neopard 于 2016 年 4 月隐私政策中为其 TLS 拦截与数据收集辩称：用于开展市场研究的移动使用情况评估）
>
> **【原文转述话术】**
> * IMC 2016 报告指出，67% 的安卓 VPN 应用在 Google Play 页面宣称提供在线隐私安全保护、反监控及突破地区限制/审查的加密隧道；ActMobile 后续在遭到披露后也才于新版 `DashVPN` 与 `DashNet` GUI 中新增提示，询问用户同意安装根证书以开启所谓的“TLS 拦截与流量加速（traffic acceleration）”。

#### 阶段 2：`<service>` 清单隐匿权限声明与全流量/自定义 MDM 接管诱导

* **行为序列与强迫交互**：
  1. **应用商店权限展示盲区**：开发者在 `AndroidManifest.xml` 中若将 `BIND_VPN_SERVICE` 限制声明在 `<service>` 标签内部（而非全应用范围），Google Play 应用详情页展示的权限清单中将**不会显示该 VPN 权限**，使用户在下载前无从察觉应用具备接管全局流量的能力。
  2. **系统接管弹窗诱导确认**：应用首次启用虚拟网卡时，Android 系统会弹出请求用户批准创建虚拟网络接口的对话框，并在连接期间显示常驻系统通知；同时部分应用兼容或声明厂商定制企业 MDM VPN 权限（如三星 Knox 的 `android.permission.sec.MDM_ENTERPRISE_VPN`、`android.permission.sec.MDM_VPN`、Cisco `MODIFY_VPN` 与 Juniper `JUNIPER_VPN_ACCESS`）。由于缺乏技术背景，普通用户往往直接点击允许。
  3. **跨界敏感权限捆绑索取**：除基础网络访问外，高达 **82%** 的 VPN 应用越界申请读取账户（`GET_ACCOUNTS`、`USE_CREDENTIALS`、`MANAGE_ACCOUNTS`）、读取/发送短信（`READ_SMS`、`SEND_SMS`）、系统日志（`READ_LOGS`）、通讯录及悬浮窗（`SYSTEM_ALERT_WINDOW`）等高危权限——如含广告木马的 `OkVpn`/`EasyVpn` 申请 `SYSTEM_ALERT_WINDOW` 以在其他应用上层强弹广告，含间谍软件的 `sFly Network Booster` 申请 `READ_SMS` 与 `SEND_SMS`（存在读取短信及向高资费号码发信风险），`DroidVPN` 与 `tigerVPN` 申请 `READ_LOGS` 读取含终端 IP、无线网络制式与错误信息的系统日志（文档警示可能暴露其他应用密码等敏感数据）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方自绘诱骗弹窗原话（仅触发 Android 原生 `BIND_VPN_SERVICE` 授权框与常驻通知）。

#### 阶段 3：虚拟网卡流量汇聚、追踪 SDK 采集与隧道明文/DNS/IPv6 泄漏

* **行为序列与强迫交互**：
  1. 用户授权后，Android VPN API 将全局路由流量引导至该应用控制的虚拟网络接口，任何向该接口的写操作均可像外部收包一样向系统注入报文；但除 **4%** 仅在本地搭建透明代理（如防毒、抓包与本地防火墙）外，**96%** 的应用将用户流量转发至第三方外部节点（美国占免费 VPN 出口的 77%、高级 VPN 的 90%；18% 的应用甚至未公开终结服务器托管实体）。
  2. **高密度第三方追踪器植入**：所有 VPN 应用中 **67%**（且在声称保护隐私的免费 VPN 中高达 **75%**）内置至少 1 个第三方追踪/分析/广告库，8% 内嵌 ≥5 个；高安装量的 `Flash Free VPN` 与 `Betternet`（合计安装超 600 万）分别植入 **11 个**与 **14 个**追踪库，`SurfEasy` 与 `Ip-Shield VPN` 则嵌入 `NativeX`、`Appflood` 用于定向广告变现。
  3. **P2P 住宅出口风险与加密失效**：6% 免费与 15% 高级 VPN 的出口 IP 位于住宅宽带 ISP（如 `Hola` 明确采用社区 P2P 转发，使普通用户设备可能被动替其他节点中继外发流量；测试 `HideMyAss` 时亦观测到指向 JP Morgan 与 LinkedIn 的非关联外源流）；更严重的是，**18%** 的 VPN 应用（免费 19%、高级 10%）使用**未加密**基础 TCP/HTTP 隧道，**84%** 未将 IPv6 流量接入隧道，**66%** 未通过隧道转发 DNS 查询（55% 免费与 60% 高级 VPN 重定向至 Google DNS，7% 免费与 10% 高级 VPN 指向自建 DNS 解析器），使中间人或 Wi-Fi 热点可直接窥探用户明文浏览与域名请求。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：在途 HTTP 篡改、`<iframe>` JS 注入、电商劫持与自签根证书 TLS 中间人窃密

* **行为序列与强迫交互**：
  1. **非透明代理篡改与 `<iframe>` JavaScript 注入**：Netalyzr 实测显示，在可测 VPN 中 **66%** 在多端口存在终结流量的非透明代理（其中仅 18% 在商店说明中提及代理功能），**47%** 免费与 **55%** 高级 VPN 默认修改 HTTP 流量（14% 改写 HTTP 头或报文体、4% 转码压缩图片）。`Hotspot Shield Free VPN Proxy` 与 `WiFi Protector VPN` 进一步利用隧道控制权，在用户浏览的 HTTP 网页中主动注入隐藏 `<iframe>` 与 JavaScript 代码用于广告展示与用户追踪（`WiFi Protector` 开发团队后向研究者证实其免费版通过注入 JS 投放广告与追踪）。
  2. **电商流量劫持重定向变现**：当用户经由 `HotspotShield` 访问电商网站（实测覆盖 `alibaba.com`、`ebay.com`、`target.com`、`bestbuy.com`、`overstock.com`、`newegg.com` 与 `macys.com`）时，其内置代理将 HTTP 请求直接拦截并重写为 `http://anchorfree.us/rdr.php?q=...`，将流量转经广告联盟合作方 **Conversant Media**（`dpbolvw.net`，隶属 `valueclick.com`）或 **Viglink**（`api.viglink.com/api/click?key=...`）后再跳转目标商城，借联盟返佣收割用户购物流量。
  3. **篡改受信任根证书库实施全量/定向 TLS 中间人拦截**：4 款免费 VPN（`Packet Capture`、`DashVPN`、`DashNet` 与 `Exalinks Neopard`）利用 Android `KeyChain` API 诱导用户安装自签根证书（`Packet Capture`、`ActMobile`、`Exalinks Root`），随后在 TLS 握手期间动态签发伪造域名证书：
     * `Packet Capture` 对所有域名无差别实施 TLS 拦截（甚至覆盖启用证书绑定的应用）；
     * `DashVPN`、`DashNet`（ActMobile 出品，界面与说明中对用户**零警示**）及 `Exalinks Neopard` 以“网络流量加速”为名，定向拦截 `mail.google.com`、`mail.yahoo.com`、`www.bankofamerica.com`、`www.chase.com`、`www.hsbc.com`、`www.simple.com`、`www.amazon.com`、`www.ebay.com`、`www.facebook.com`、`www.twitter.com`、`www.linkedin.com`、`www.outlook.com`、`www.qq.com`、`www.taobao.com` 等高价值邮箱、银行、电商与社交站点通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`AndroidManifest.xml` 清单声明隐匿与自定义 MDM 权限（IMC 2016 §2–§3）**：
  * **Google Play 权限展示绕过**：开发者可通过在 `<service>` 标签内部（而非全应用顶层）声明 `android.permission.BIND_VPN_SERVICE`，使该高危流量接管权限从 Google Play 商店公开权限列表中隐身，必须使用 `ApkTool` 反编译 APK 检查 `AndroidManifest.xml` 才能检出。
  * **厂商定制企业 VPN 权限表**：
    * Cisco：`com.cisco.anyconnect.vpn.android.MODIFY_VPN`
    * Juniper：`com.juniper.permission.JUNIPER_VPN_ACCESS`
    * Samsung：`android.permission.sec.MDM_VPN`
    * Samsung KNOX：`android.permission.sec.MDM_ENTERPRISE_VPN`
* **静态权限与敏感 API 映射及代理重定向/TLS 拦截原语（IMC 2016 §4–§5）**：
  * **SMS 与权限 API 静态关联**：借助 PScout 权限映射检查反编译代码，追踪与 `READ_SMS` 等权限关联的 `preSendSmsWorker`、`handleSmsReceived` 方法调用，以及借助 `KeyChain.createInstallIntent()` 触发自签根证书安装的行为。
  * **电商 HTTP 流量劫持 URL 重写模式（`HotspotShield` 实测载荷）**：
    ```text
    # 指向 alibaba.com 的拦截重定向链（经 Conversant Media / valueclick 合作域名 dpbolvw.net）
    http://anchorfree.us/rdr.php?q=http://www.dpbolvw.net/click-7772790-12173149-1427959067000

    # 指向 ebay.com 的拦截重定向链（经 Viglink，携带 Referral: anchorfree.us/contentdiscovery2）
    http://api.viglink.com/api/click?key=4372c7dabb08e4e38d97c4793cf6edb3
    ```
  * **DOM 对比检测 JS 注入**：利用 `Selendroid` 对比同一页面在直连与经 VPN 代理后的渲染 HTML 源码及 DOM 树差异，识别 `HotspotShield` 与 `WiFi Protector VPN` 注入的 `<iframe>` 与广告追踪脚本；并借助 OpenSSL 与 ICSI Certificate Notary 验证服务器证书链以识别伪造 CA 签发的 TLS MITM 会话。
* **MVDroid 基于清单权限特征的 1D-CNN 恶意 VPN 静态检测模型（PMC10069720）**：
  * **特征工程与样本平衡**：针对 2021 年 11 月采集的 1,300 款 Android VPN APK（经 VirusTotal >70 款引擎扫描，至少 1 款报毒即标为恶意，得 1,179 良性 / 121 恶意），提取 184 个二值化 `AndroidManifest.xml` 权限位（`0/1`）；训练前使用 SMOTE 对少数类恶意样本过采样至 1,179 条以平衡正负样本，并剔除 0 值占比 ≥85% 的稀疏权限列。
  * **神经网络结构与实测性能**：采用 1D-CNN 结构（`Input Layer: (184, 1)` → `Conv1D(filters=4, kernel=2, ReLU)` → `MaxPooling(pool_size=2)` → `Flatten` → `Dense(500, ReLU)` → `Dense(1, Sigmoid)`，Adam 优化器学习率 `0.01`，20 epochs，batch size `16`）；5 折交叉验证平均取得 **Accuracy 92.81%**、**Precision 91.97%**、**Recall 93.91%**、**F1 92.91%**，优于同期对比的 KNN（91.1%）、MLP（89.1%）、Decision Tree（89.1%）与 Random Forest（88.1%）。

![静态检测模型实景（报告原图）：MVDroid 基于 184 维 Android 清单权限特征的一维卷积神经网络（CNN）分层架构图](../../../../assets/report_screenshots/p1_perm/pmc-ncbi-nlm-nih-gov-2c93ebbbf9_69bb7826.png)

![静态检测模型实景（报告原图）：MVDroid 恶意 VPN 分类器在 5 折交叉验证中各轮次训练与测试准确率收敛曲线](../../../../assets/report_screenshots/p1_perm/pmc-ncbi-nlm-nih-gov-2c93ebbbf9_bac7d301.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MVDroid: An Android Malicious VPN Detector Using Neural Networks on BIND_VPN_SERVICE Abuse - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10069720)
  * [An Analysis of the Privacy and Security Risks of Android VPN Permission-enabled Apps & MDM_ENTERPRISE_VPN - IMC](https://imikr4m.github.io/files/imc_vpn.pdf)
