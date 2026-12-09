# [事件] 搜索竞价恶意广告克隆Grammarly桌面端下载落地页诱导用户运行信息窃密木马案

* **攻击类型**：恶意搜索广告投毒与品牌仿冒下载诱导（Malvertising / 伪装过审白站隐蔽分流 + 捆绑正版安装包执行窃密木马）
* **活跃时间与地区**：2022 年 11 月下旬至 12 月（Guardio Labs 于 2022 年 12 月 28 日披露，The Hacker News 于 2022 年 12 月 29 日报道） · 主要面向美国与加拿大用户，基础设施服务器多部署于俄罗斯 · 关联规模化团伙（Vermux）部署数百个仿冒域名与伪装站点，相关仓库持续活跃超 1 个月并近乎每日更新载荷
* **涉事软件与样本**：
  * **仿冒软件与品牌**：Grammarly（核心披露案例）；同系列“MasquerAds”及 Vermux 活动亦仿冒 MSI Afterburner、Blender、AnyDesk、Dashlane、Malwarebytes、Microsoft Visual Studio、Slack、Zoom、OBS、uTorrent、Audacity、Brave、Norton Antivirus 及 America First Bank
  * **涉案域名**：过审伪装站 `grammalry[.]org`；钓鱼落地页 `gramm-arly[.]com`、`gramnarly[.]com`、`grammartly[.]org`；同类 GPU 诱饵域名 `afterbern[.]live`
  * **恶意家族与载荷**：Raccoon Stealer、Vidar 信息窃密木马及基于 Python 编译的门罗币（Monero）挖矿程序；典型下载文件为捆绑正版软件的 `Grammarly.exe`、MSI 安装包或木马化 ZIP 压缩包
  * **载荷托管渠道**：Dropbox、OneDrive、Discord CDN、GitHub（如 `MyNameisVermux`、`Dor4il135` 账户下的 `sofwarefree` 仓库）及 BitBucket
  * **已披露样本 SHA-256**：`3baf692a1589355af206f4e3886a09fe8997f0b62c78c1403556285eaba40e94`（源自 `grammartly[.]org` 的 `Grammarly.exe`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索竞价投毒与白站隐蔽分流

* **行为序列与强迫交互**：
  1. 攻击者在 Google Ads 竞价“Grammarly”等高需求软件关键词，并以直访呈正常业务的误拼域名（如 `grammalry[.]org`）提交审核，使其广告置顶展示于搜索结果页。
  2. 当目标用户点击置顶推广链接时，广告跳转携带一次性 Google 点击标识（`gclid`）；攻击者服务端实时校验该标识及访问者的地理位置、User-Agent 等条件。
  3. 仅对符合目标画像的真实点击者执行服务端静默重定向至仿冒下载站；若爬虫、审核人员或普通访客直接访问原域名，则仅呈现无关的良性站点以规避平台审查。
* **真实诱骗原话 / 界面文案**：

> **【过审伪装白站页面文案（仅向直访者与审核爬虫展示）】**
> * `"Christian Heating and Air-Conditioning"`（“基督教供暖与空调服务”）

![阶段 1 实景（报告原图）：Google Ads 正常推广搜索结果的点击与跳转流程示意](../../assets/report_screenshots/p1_perm/guard-io-ff2d6ce261_4e74fe42.png)

![阶段 1 实景（报告原图）：MasquerAds 攻击者在搜索广告点击后将用户静默劫持至仿冒站并投递托管恶意软件的完整链路示意](../../assets/report_screenshots/p1_perm/guard-io-ff2d6ce261_bf4441b4.png)

#### 阶段 2：克隆官网落地页展示与载荷下载诱导

* **行为序列与强迫交互**：
  1. 受害者经服务端隐蔽跳转后，直接落地至视觉高度复刻官方风格的误拼域名页面（如 `gramm-arly[.]com`、`gramnarly[.]com`、`grammartly[.]org`），全程无感知经过前序伪装白站。
  2. 同类规模化活动（如 Vermux 仿冒 MSI Afterburner 的 `afterbern[.]live` 与 Blender 下载页）采取相同手法，依托搜索引擎信誉与官网高仿界面诱导用户点击下载。
  3. 下载按钮指向托管于 Dropbox、OneDrive、Discord CDN、GitHub 或 BitBucket 等正规文件/代码托管服务的木马化安装程序（EXE、MSI 或 ZIP 归档）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字文案。

#### 阶段 3：捆绑正版软件安装与体积膨胀规避

* **行为序列与强迫交互**：
  1. 受害者运行下载的 `Grammarly.exe` 等安装包后，程序前台正常执行并安装一份真实的 Grammarly 桌面软件副本，消除用户对假冒安装包的警觉。
  2. 与此同时，安装包内嵌的独立恶意可执行组件在后台静默释放运行，实现无感植入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：后台静默窃密与算力/资产收割

* **行为序列与强迫交互**：
  1. 后台恶意组件根据当日投放配置执行不同载荷：Grammarly 案例中投递 Raccoon Stealer 或 Vidar 信息窃密木马，盗取浏览器及系统中的登录凭据、加密货币钱包与金融账户信息。
  2. 在面向显卡用户的同类 Vermux 活动中，载荷结合 Vidar 远控窃密与自定义编译的门罗币挖矿程序，持续窃取受害者数字资产并劫持本地 GPU 算力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **一次性服务端斗篷机制**：依赖 `gclid` 参数的单次有效校验，结合访客地理位置与客户端特征在服务端完成分流，确保自动化爬虫与人工复核无法复现钓鱼落地页。
* **正版软件捆绑伪装**：恶意安装包同步携带合法客户端（如 Grammarly）并完成正常安装流程，从交互体验层面掩盖后台恶意行为。
* **大体积零字节填充（File Bloating）**：向安装程序或压缩容器填充大量全零数据，将文件体积扩增至 500 MB 以上，超出常见自动化沙箱与终端安全引擎的最大扫描限制，并使恶意代码指纹在整体文件中的占比低于 1%。
* **高频载荷轮换与高信誉宿主借道**：攻击者几乎每日微调重编译二进制以变更静态哈希，交替分发 Raccoon、Vidar 与挖矿载荷，并依托 GitHub、Dropbox、Discord CDN 等白名单托管域名降低网络侧拦截率。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Guardio Labs - MasquerAds Abused by Threat Actors](https://guard.io/labs/masquerads-googles-ad-words-massively-abused-by-threat-actors-targeting-organizations-gpus)
  * [The Hacker News - New Malvertising Campaign via Google Ads Targets Popular Software](https://thehackernews.com/2022/12/new-malvertising-campaign-via-google.html)
