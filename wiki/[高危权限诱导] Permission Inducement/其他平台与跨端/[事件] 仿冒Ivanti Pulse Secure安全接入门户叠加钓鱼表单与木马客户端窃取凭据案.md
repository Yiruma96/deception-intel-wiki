# [事件] 仿冒Ivanti Pulse Secure安全接入门户叠加钓鱼表单与木马客户端窃取凭据案

* **攻击类型**：搜索引擎投毒与木马化安全客户端窃密（Bing SEO 投毒 × 基于 HTTP Referer 隐蔽的条件内容投递 × 仿冒 Ivanti Pulse Secure 官方下载门户 × 捆绑合法安装包的 EV 签名窃密木马 `Win32_PWS_Agent`）
* **活跃时间与地区**：2025 年 9 月至 10 月（仿冒域名 `ivanti-secure-access[.]org` 注册于 2025 年 9 月 14 日、`ivanti-pulsesecure[.]com` 注册于 2025 年 9 月 19 日，样本签名时间为 2025 年 9 月 26 日，Zscaler Threat Hunting 于 2025 年 10 月 3 日披露） · 全球范围（主要针对企业远程办公及 VPN 客户端下载搜索用户） · 分析时 VirusTotal 上仅 2/58 家安全引擎将载荷 MD5 `6e258deec1e176516d180d758044c019` 检出为恶意；历史同源 TTP 曾被用于横向移动并最终部署 Akira 勒索软件。
* **涉事软件与样本**：
  * **被仿冒正版软件**：Ivanti Pulse Secure VPN 客户端（`Ivanti Pulse Secure` / `Ivanti Secure Access`）
  * **木马化安装包与释放组件**：`Ivanti-VPN.msi`（内部捆绑正版安装程序及恶意 DLL `dwmapi.dll`、`pulse_extension.dll`，Zscaler 检出名 `Win32_PWS_Agent`）
  * **样本哈希**：
    * MD5：`6e258deec1e176516d180d758044c019`、`32a5dc3d82d381a63a383bf10dc3e337`
    * SHA-256（VirusTotal 链接记录）：`c31af2c52dde677c33f8bd9e2a35c21ffd585e7c7b8e9981aa8c5afc89fed006`
  * **代码签名证书信息**：
    * 签名主体（Name）：`Hefei Qiangwei Network Technology Co., Ltd.`
    * 签发机构（Issuer）：`Certum Extended Validation Code Signing 2021 CA`
    * 签名时间：`2025-09-26 15:18:00 UTC`（证书有效期：`2025-09-11 04:00 AM` 至 `2026-09-11 04:00 AM`）
    * 证书指纹（Thumbprint）：`EC443DE3ED3D17515CE137FE271C885B4F09F03E`；序列号（Serial Number）：`03 DA 15 56 39 34 7F BB 82 41 45 02 43 F3 81 8E`
  * **仿冒域名与载荷分发 URL**：`ivanti-pulsesecure[.]com`、`ivanti-secure-access[.]org`、`shopping5[.]shop`（`shopping5[.]shop/?file=ivanti`）、`netml[.]shop`（`netml[.]shop/get?q=ivanti`）
  * **C2 服务器与外传路径**：`4[.]239[.]95[.]1:8080`（Microsoft Azure 云基础设施 IP段），HTTP POST 路径 `/income_shit`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：Bing SEO 投毒劫持 VPN 客户端下载搜索流量

* **行为序列与强迫交互**：
  1. 企业远程办公人员在搜索引擎（主要针对 Bing）检索 `"Ivanti Pulse Secure Download"` 等官方客户端下载关键词。
  2. 攻击者通过 SEO 投毒将仿冒域名 `ivanti-pulsesecure[.]com`（2025 年 9 月 19 日注册）与 `ivanti-secure-access[.]org`（2025 年 9 月 14 日注册）推升至 Bing 搜索结果前列，诱导用户点击仿冒链接。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者重点针对 Bing 搜索引擎对 `"Ivanti Pulse Secure Download"` 等关键词结果实施投毒，将指向相似域名 `ivanti-pulsesecure[.]com` 与 `ivanti-secure-access[.]org` 的条目置于搜索结果顶部。

---

#### 阶段 2：基于 HTTP Referer 的高仿 Ivanti 安全接入门户条件投递

* **行为序列与强迫交互**：
  1. 受害者从 Bing 搜索结果点击仿冒链接后，页面后端校验请求的 HTTP Referer 头：仅当访客来源 URL 包含 Bing 时，才动态呈现像素级复刻的官方 Ivanti Pulse Secure 客户端下载页面。
  2. 若安全分析人员或自动化扫描器直接访问同一域名（缺少 Bing 引荐来源头），页面则只返回无任何下载按钮的良性/无害网页内容，以此误导安全工具将该域名判定为正常站点。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 点击仿冒 Ivanti 的链接后，用户会被导向由威胁行为者控制的仿冒网站，该站点高度复刻官方 Ivanti Pulse Secure 下载页，向目标展示看似正版的 VPN 客户端下载入口（"Upon clicking the link impersonating Ivanti, the user is directed to a threat actor-controlled website designed to impersonate the official Ivanti Pulse Secure download page."）。

---

#### 阶段 3：点击下载触发后台多跳拉取 EV 签名木马安装包

* **行为序列与强迫交互**：
  1. 受害者在仿冒下载页面点击下载按钮后，网页在后台向 `shopping5[.]shop/?file=ivanti` 发起 HTTP 请求。
  2. 该中转接口随后引导浏览器从 `netml[.]shop/get?q=ivanti` 下载木马化安装包 `Ivanti-VPN.msi`（MD5：`6e258deec1e176516d180d758044c019`）。
  3. 该 `.msi` 安装包不仅与正版 Ivanti 安装程序捆绑以保持正常安装体验，还携带由 `Certum Extended Validation Code Signing 2021 CA` 签发给 `Hefei Qiangwei Network Technology Co., Ltd.` 的有效 EV 代码签名证书，在端侧制造“受信任官方签名程序”的假象并降低安全软件拦截率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术。

---

#### 阶段 4：本地解析 `connectionstore.dat` 窃取 VPN 服务器配置与凭据外传

* **行为序列与强迫交互**：
  1. 受害者双击运行 `Ivanti-VPN.msi` 后，安装器除部署正版软件外，还会同步释放近期修改的恶意 DLL 文件 `dwmapi.dll` 与 `pulse_extension.dll`。
  2. 恶意 DLL 执行后，在受害主机定位硬编码路径下的 Ivanti Pulse Secure 连接配置文件 `C:\ProgramData\Pulse Secure\ConnectionStore\connectionstore.dat`，读取并解析其中保存的企业 VPN 服务器 URI（URL/网关地址）。
  3. 恶意代码将提取到的 VPN 服务器 URI 与硬编码的用户名、密码字段拼接构造外传数据串，并在与控制端握手期间执行简单的基于 XOR 的反混淆流程。
  4. 最终恶意程序通过 HTTP POST 请求向部署在 Microsoft Azure 网段（LOTS 隐蔽技术）的硬编码 C2 地址 `4[.]239[.]95[.]1:8080/income_shit` 外传窃取的企业 VPN 连接数据；历史同源攻击中，窃取的 VPN 凭据被用于企业内网侦察、横向移动并最终部署 Akira 勒索软件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基于 HTTP Referer 的动态隐身（Cloaking）**：
  * 仿冒站群检测访问请求中的 `Referer` 头部是否来自 Bing 搜索；非 Bing 引荐直接访问仅返回无下载链接的良性页面，绕过常规爬虫与 URL 信誉检测。
* **EV 代码签名与正版安装包捆绑（Trojanized MSI）**：
  * `Ivanti-VPN.msi` 内嵌正版 Ivanti 安装程序并释放恶意 DLL（`dwmapi.dll`、`pulse_extension.dll`）；相关二进制文件于 2025 年 9 月 26 日使用 `Certum Extended Validation Code Signing 2021 CA` 签发的 EV 证书（主体 `Hefei Qiangwei Network Technology Co., Ltd.`，指纹 `EC443DE3ED3D17515CE137FE271C885B4F09F03E`）签名，在分析初期 VirusTotal 检出率仅 2/58。
* **本地连接配置解析与 Azure C2 外传逻辑**：
  * 硬编码定位本地客户端配置路径：`C:\ProgramData\Pulse Secure\ConnectionStore\connectionstore.dat`，解析提取用户保存的 VPN 网关 URI。
  * 与硬编码凭据组合后，在网络握手阶段进行简单 XOR 反混淆，经 HTTP POST 发送至 `4[.]239[.]95[.]1:8080/income_shit`（利用 Microsoft Azure 公有云 IP 实施 LOTS 流量伪装）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Search, Click, Steal: The Hidden Threat of Spoofed Ivanti VPN Client Sites - Zscaler](https://www.zscaler.com/blogs/security-research/spoofed-ivanti-vpn-client-sites)
