# [事件] 寄生IPFS去中心化网关托管高仿WeTransfer模糊文件列表模态框诱输企业邮箱密码

* **攻击类型**：寄生去中心化存储（IPFS）公共网关托管的高仿品牌文件传输与云盘登录凭据钓鱼（Credential Phishing / Living-off-Trusted-Infrastructure）
* **活跃时间与地区**：2023年3月1日—2023年4月30日观测爆发（2023年5月16日 Netskope Threat Labs 发布报告） · 主要波及北美与亚太地区（North America and Asia Pacific） · 2个月内流向 IPFS 钓鱼页面的访问流量增长 7 倍，重点针对金融服务（Financial Services）、银行业（Banking）与科技（Technology）行业
* **涉事软件与样本**：伪装品牌涵盖 `WeTransfer`、`SharePoint`、`DHL`、`OneDrive` 及企业 `SSO` 等；滥用的 IPFS 公共网关包括 `cloudflare-ipfs[.]com`、`cf-ipfs[.]com`、`gateway[.]pinata[.]cloud`、`ipfs[.]eth[.]aragon[.]network`、`ipfs[.]best-practice[.]se`、`nftstorage[.]link`、`astyanax[.]io`、`via0[.]com`、`ipfs[.]runfission[.]com`、`ipfs[.]jpu[.]jp`、`ipfs[.]kaleido[.]art`；相关检测规则与恶意家族标识为 `JS:Trojan.Cryxos.9632`、`Script-JS.Trojan.Cryxos`、`Document-HTML.Phishing.Generic`、`Gen.DetectBy.NetskopeAI.Phishing`；典型钓鱼路径包括 `/lndex-wetransfer[.]html`、`/12admadwetransfredirect[.]html`、`/sharep[.]html`、`/one-drive[.]html`、`/resultsbox18_onedrive44649[.]html`、`/dropmebox22_ofic4[.]html`、`/sso/index[.]html` 等（共披露 160 余条 IPFS 网关 IOC URL）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：基础设施部署与诱饵投递（寄生 IPFS 去中心化网关）

* **行为序列与强迫交互**：
  1. **上传静态钓鱼 HTML 至多节点去中心化存储**：攻击者利用 IPFS 桌面端（IPFS Desktop Application）、浏览器原生支持/扩展（Brave 或 IPFS Companion）或第三方固定服务（Pinning Service），以极低乃至零成本将伪装成文件传输或云文档的静态钓鱼网页上传至 IPFS 网络，生成基于内容加密哈希的永久内容标识符（CID，Content Identifier）。由于内容分发在多个独立节点之上，即使部分节点下线仍可访问，且安全人员需逐节点请求下线，抗封禁极强。
  2. **通过公共 HTTP-to-IPFS 网关暴露可访问链接**：攻击者将含 CID 的资源经由 `cloudflare-ipfs[.]com`、`gateway[.]pinata[.]cloud`、`nftstorage[.]link` 等公共网关转换为标准 HTTPS 链接（采用 `hxxps://<gateway URL>/ipfs/CID/optional_path/file.html` 或 `hxxps://<CID>.ipfs.<gateway>/optional_path/file.html` 两种格式），未对网关域名作额外伪装即直接用于投递。
  3. **以“工作相关文件附件”为诱饵触达受害者**：主要针对北美与亚太地区的金融、银行及科技行业员工，利用通用工作相关文件名作为社会工程学诱饵，诱导收件人点击 IPFS 网关链接查收文件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者以文件附件为诱饵，绝大多数钓鱼活动采用通用工作相关文件名（`"generic work-related file names"`）作为社会工程学手段，诱导受害者点击打开托管于 IPFS 网关的文件链接。

![阶段 1 实景（报告原图）：IPFS 内容寻址文件对象与 CID 结构示例（dag-pb UnixFS，包含本地与公共网关查看入口）](../../assets/report_screenshots/p2_cred/www-netskope-com-c77af6cb3d_8d9bbe2d.png)

![阶段 1 实景（报告原图）：IPFS 公共网关检测工具展示的可用 HTTP 网关节点列表（含 cloudflare-ipfs.com、gateway.pinata.cloud、via0.com 等被滥用节点）](../../assets/report_screenshots/p2_cred/www-netskope-com-c77af6cb3d_e309f7a2.png)

#### 阶段 2：诱导进入高仿传输/云盘落地页

* **行为序列与强迫交互**：
  1. 受害者点击钓鱼链接后，浏览器经由公共 IPFS 网关加载静态 HTML 页面（如 `lndex-wetransfer[.]html`、`sharep[.]html`、`one-drive[.]html` 等），页面整体视觉与交互沿用传统高仿品牌模板。
  2. 根据目标品牌不同，落地页分别呈现高度仿真的 `WeTransfer` 文件接收界面、`SharePoint` 文档分享页面或 `DHL` 物流单据页面，使受害者误认为正在访问合法的企业协作或快递通知页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案文本。

#### 阶段 3：端内凭据诱导与连续失败探测

* **行为序列与强迫交互**：
  1. 钓鱼页面在前端弹出企业邮箱或单点登录凭据输入框，诱导受害者输入账号密码以验证身份并获取所列“工作文件”。
  2. 页面内嵌 JavaScript 脚本会刻意制造多次“登录失败”提示（`"After several failed attempts of logging in"`），促使受害者反复确认并重新输入正确密码，减少拼写错误导致的无效凭据并提高捕获准确率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面弹窗文字。

#### 阶段 4：凭据异步外传与跳转合法域名消疑

* **行为序列与强迫交互**：
  1. **异步回传凭据至新注册域名或被攻陷网站**：所有此类 IPFS 钓鱼站点均将前端收集到的企业邮箱账号与密码，通过后台 POST 请求发送至攻击者控制的新注册域名（Newly Registered Domain）或已被入侵的第三方网站（Compromised Website）。
  2. **按邮箱域名自动重定向至真实官网**：在经历预设次数的模拟登录失败后，前端脚本解析受害者输入的电子邮箱域名后缀，将浏览器自动重定向至对应的合法官方网站（例如真实企业邮箱或官方服务门户），借此打消受害者对钓鱼页面的怀疑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **IPFS 寻址与网关路径伪装特征**：
  * **双路径模式**：同时使用路径型 `https://<gateway>/ipfs/<CID>/<path>.html` 与子域型 `https://<CID>.ipfs.<gateway>/<path>.html`，常见网关包含 `cloudflare-ipfs[.]com`、`cf-ipfs[.]com`、`gateway[.]pinata[.]cloud`、`ipfs[.]eth[.]aragon[.]network`、`ipfs[.]best-practice[.]se`、`nftstorage[.]link`、`via0[.]com` 与 `ipfs[.]runfission[.]com`。
  * **高仿诱饵文件名与路径**：报告披露的真实 IOC 中可见大量品牌拼写仿冒与业务路径构造，如 `lndex-wetransfer[.]html`、`12admadwetransfredirect[.]html`、`sharep[.]html`、`one-drive[.]html`、`resultsbox18_onedrive44649[.]html`、`dropmebox22_ofic4[.]html`、`sso/index[.]html`、`pl2auth[.]html` 与 `kapdfonline[.]html`。
* **前后端对抗逻辑（据报告源码截图分析）**：
  * **前端外传与回环防疑**：HTML/JS 代码将表单凭据直接 POST 至新注册域名或失陷站点；同时统计登录尝试次数，在多次返回错误后读取用户输入邮箱的域名部分，执行向真实合法网站的重定向逻辑以规避察觉。
  * **恶意脚本归类**：Netskope Threat Protection 将相关载荷识别为 `JS:Trojan.Cryxos.9632`、`Script-JS.Trojan.Cryxos` 与 `Document-HTML.Phishing.Generic`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Netskope Threat Labs: IPFS Used to Host WeTransfer Phishing Content](https://www.netskope.com/blog/interplanetary-file-system-a-decentralized-place-to-host-phishing-content)
