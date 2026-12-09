# [事件] Google恶意广告仿冒OBS Studio官网下载页投递MSIX安装包落地FakeBat

* **攻击类型**：搜索引擎恶意广告（Search-based Malvertising）与条件重定向隐蔽跳转（Cloaking）+ 仿冒官网投递有效签名 MSIX 安装包加载器（FakeBat）
* **活跃时间与地区**：2024年2月至2024年3月（报告发布于 2024年3月12日） · 全球（报告表格观测面向美国 `US` 的广告投放，同时入侵 10 个阿根廷 `.ar` 域名合法站点作跳板，仿冒域名托管于俄罗斯主机商 DataLine） · 2024年2月记录到的搜索恶意广告事件数量较此前几乎翻倍（almost doubling），波及 OBS Studio、Bandicam、Braavos 智能钱包、OpenProject、OneNote、Epic Games、Blender、Trello、Notion、Parsec、FreeCAD、Inkscape、Slack、Ginger 等十余个软件品牌
* **涉事软件与样本**：
  * **仿冒目标与诱饵域名**：OBS Studio（`obs-software[.]cc`）、Bandicam（`bandi-cam[.]cc`）、Braavos 智能钱包（`breavas[.]app`）、OpenProject（`open-project[.]org`）、OneNote（`onenote-download[.]com`）、Epic Games（`epicgames-store[.]org`）、Blender（`blcnder[.]org`）、Trello（`trelconf[.]com`、`trelconf[.]net`）、Notion（`noitons[.]net`）；报告及统计表另提及 Parsec（`parsec-app[.]site`、`parsec-app[.]org`、`ethicalres[.]com`）、Inkscape（`lnkscape[.]com`）、Slack（`funtennisbr[.]com`）、FreeCAD、Ginger
  * **恶意广告投放商 ID 与跳板站点**：广告主 ID 包括 `CYNTHIA KELLY`、`03502448007712866305`、`Wilmer Genaro`、`Adilene Ornelas`、`SIMON-PIER BEGIN`、`Manasse Ngoy`；滥用短链及子域名跳板（如 `parsec[.]amnaayesha[.]com`、`notnon[.]page[.]link/29hQ`、`Inkscape[.]ratlamiswaad[.]com`、`parsec[.]rgcsmpilkhuwa[.]com`、`parsec[.]onelink[.]me/ZG8x/q0s...`、`parsec[.]teccasual[.]com`、`sulack[.]page[.]link/mVFa`）及 10 个被入侵阿根廷网站（`cecar[.]com[.]ar`、`estiloplus[.]tur[.]ar`、`disenoymas[.]com[.]ar`、`barcala[.]com[.]ar`、`elchubutense[.]com[.]ar`、`argentec[.]com[.]ar`、`culturabritanicacba[.]org[.]ar`、`starfirematafuegos[.]com[.]ar`、`tecnologiaag[.]com[.]ar`、`anelli[.]com[.]ar`）
  * **安装包与有效签名证书**：MSIX 安装包均采用有效数字证书签名，证书实体为 `Consoneai Ltd`；下载链路与载荷文件名包括 `bezynet[.]com/OBS-Studio-30[.]0[.]2-Full-Installer-x64[.]msix`、`bezynet[.]com/Bandicam_7[.]21_win64[.]msix`、`church-notes[.]com/Braavos-Wallet[.]msix`、`church-notes[.]com/Epic-Games_Setup[.]msix`、`church-notes[.]com/Onenote_setup[.]msix`、`avr-energie[.]com/Trello-Full-Installer-x64.msix`、`avr-energie.com/Notion%20Setup%203.2.1.msix`
  * **恶意家族、基础设施与 C2**：FakeBat（MSIX 封装高度混淆 PowerShell 脚本）；托管节点 DataLine（`78.24.180[.]93`）；C2 服务器 `62.204.41[.]98` 及 `ads-pill[.]xyz`、`ads-pill[.]top`、`ads-tooth[.]top`、`ads-tooth[.]xyz`、`ads-analyze[.]top`、`ads-analyze[.]xyz`、`ads-analyze[.]site`、`ads-eagle[.]xyz`、`ads-eagle[.]top`、`ads-hoop[.]top`、`ads-hoop[.]xyz`、`ads-creep[.]xyz`、`ads-creep[.]top`、`ads-moon[.]top`、`ads-moon[.]xyz`、`ads-work[.]top`、`ads-work[.]site`、`ads-work[.]xyz`、`ads-star[.]top`、`ads-star[.]xyz`、`ads-star[.]online`、`ads-star[.]site`、`ads-strong[.]site`、`ads-strong[.]online`、`ads-strong[.]top`、`ads-strong[.]xyz`、`ads-change[.]online`、`ads-change[.]top`、`ads-change[.]xyz`、`ads-change[.]site`
  * **样本 SHA-256 哈希**：
    * `07b0c5e7d77629d050d256fa270d21a152b6ef8409f08ecc47899253aff78029`
    * `0d906e43ddf453fd55c56ccd6132363ef4d66e809d5d8a38edea7622482c1a7a`
    * `15ce7b4e6decad4b78fe6727d97692a8f5fd13d808da18cb9d4ce51801498ad8`
    * `40c9b735d720eeb83c85aae8afe0cc136dd4a4ce770022a221f85164a5ff14e5`
    * `f7fbf33708b385d27469d925ca1b6c93b2c2ef680bc4096657a1f9a30e4b5d18`
    * `d6a6b73c273c508417898c02a142c496158ad2d0432495bff3a4f94f574d5bc4`
    * `b2e8277064af7791a3a73479ff2f2c45be3591c96567addb9421faed3dc7e2be`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索恶意广告投放与多跳隐蔽引流（Cloaking）

* **行为序列与强迫交互**：
  1. 攻击者在 Google 搜索购买高热度开源与办公软件关键词广告位（覆盖 OBS Studio、Parsec、Notion、Inkscape、Slack、Bandicam、OneNote、Epic Games 等），以此绕过安全检查与域名黑名单。
  2. 为规避广告审核与安全检测，攻击者采用两类跳转机制：早期滥用短链/分析跳转服务（如 `page[.]link`、`onelink[.]me`）以及重新启用的过期 `.com` 子域名制造可信假象；随后升级为入侵合法站点（已发现的样本均为 `.ar` 阿根廷域名站点）充当中间跳板。
  3. 当受害者在 Google 搜索目标软件并点击置顶广告后，请求携带着 Google 的 `Referer` 标头发送至被黑合法站点或短链跳板，触发基于时间、IP 地址、User-Agent 与 Referer 的条件判断（Cloaking），仅对真实目标访客放行恶意跳转，对审计爬虫返回正常或良性目标页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：FakeBat 恶意广告投放目标品牌、地区、广告主 ID、广告 URL 与重定向域名对照表](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-24f7163ed9_1e21a3fb.png)

#### 阶段 2：条件重定向进入高仿官网并诱导下载签名 MSIX 包

* **行为序列与强迫交互**：
  1. 经条件重定向后，受害者浏览器跳转至攻击者搭建的高仿软件官网（如 `obs-software[.]cc`、`bandi-cam[.]cc`、`onenote-download[.]com`、`blcnder[.]org` 等，其中多个恶意域名托管在俄罗斯 DataLine 节点 `78.24.180[.]93`）。
  2. 页面引导受害者从独立载荷域名（如 `bezynet[.]com`、`church-notes[.]com`、`avr-energie[.]com`）下载文件名高度贴合官方版本号的安装包，如 `OBS-Studio-30[.]0[.]2-Full-Installer-x64[.]msix`、`Bandicam_7[.]21_win64[.]msix`、`Notion Setup 3.2.1.msix` 等。
  3. 投递的 `.msix` 安装包均带有以 `Consoneai Ltd` 实体签发的有效数字证书，借此在 Windows 下载与安装界面中维持外观可信度。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：双击执行签名 MSIX 安装包并释放混淆 PowerShell 载荷

* **行为序列与强迫交互**：
  1. 受害者双击运行已下载的 `.msix` 安装程序，完成界面交互放行后，安装包在本地解包释放出核心组件。
  2. 各个仿冒品牌对应的 MSIX 安装包内部结构基本一致，均内置了一段经过高度混淆处理的 PowerShell 脚本。
  3. 安装程序运行时自动执行该混淆 PowerShell 脚本，完成 FakeBat 加载器的端侧触发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：回连 C2 基础设施并筛选建档高价值受害主机

* **行为序列与强迫交互**：
  1. 内置 PowerShell 脚本执行后，主动向外连接攻击者控制的命令与控制（C2）服务器（包括 IP `62.204.41[.]98` 以及 `ads-pill[.]*`、`ads-analyze[.]*`、`ads-strong[.]*` 等系列域名）。
  2. 攻击者对回连的受害设备进行筛选与编目（cataloged），将具有进一步利用价值的目标标记留存，用于后续阶段载荷投递或深入入侵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: FakeBat Delivered via Active Malvertising Campaigns](https://www.malwarebytes.com/blog/threat-intelligence/2024/03/fakebat-delivered-via-several-active-malvertising-campaigns)
