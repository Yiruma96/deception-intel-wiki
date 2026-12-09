# [事件] Trojan.MacOS.GMERA克隆Kattana与Stockfolio交易终端官网诱导安装签名套壳应用截取屏幕与钱包Cookie案

* **攻击类型**：高危权限诱导与套壳木马分发（仿冒交易软件官网、滥用有效 Apple 开发者签名绕过 Gatekeeper，以前台正版客户端为掩护实施后台截屏与凭据窃取；核心涉及执行与防御规避、信息收集与外传）。
* **活跃时间与地区**：2019 年初至 2020 年 7 月（Trend Micro 于 2019 年 9 月披露早期 Stockfolio 变种，首批相关域名活跃于 2019 年 1–2 月；ESET 于 2020 年 4–7 月追踪到多起 Kattana 换皮战役，其中 Licatrade 样本签名时间为 2020 年 4 月 15 日，证书于 2020 年 5 月 28 日吊销） · 面向全球 macOS 股票与加密货币交易者（原文未披露确切感染量与损失金额）。
* **涉事软件与样本**：
  * **伪装应用与虚假品牌**：拼写仿冒的 `Stockfoli.app`（内置正版 `Stockfolio` v1.4.13）；像素级克隆 `Kattana` 官网与客户端的 `Cointrazer`、`Cupatrade`、`Licatrade`、`Trezarus`（及关联站点 `Latinum`）。
  * **恶意家族**：`Trojan.MacOS.GMERA`（`GMERA.A` / `GMERA.B`；ESET 检出为 `OSX/Agent.AZ` / `OSX/Agent.BA`）。
  * **涉案签名证书 / Developer ID（均已吊销）**：`Levis Toretto`（`9T4J9V8NV5`，Stockfolio 伪装版）、`Andrei Sobolev`（`A265HSB92F`，Cointrazer）、`Andrey Novoselov`（`M8WVDT659T`，Licatrade）。
  * **代表性钓鱼与通信域名**：`macstockfolio.com`、`cointrazer.com`、`cupatrade.com`、`licatrade.com`、`trezarus.com`、`stepbystepby.com` 等（托管于 Cloudflare 后，多由 `levistor777@gmail.com` 注册）。
  * **代表性样本哈希**：`Trial_Stockfoli.zip`（SHA-256：`18e1db7c37a63d987a5448b4dd25103c8053799b0deea5f45f00ca094afe2fe7`、`faa2799751582b8829c61cbfe2cbaf3e792960835884b61046778d17937520f4`）；`Licatrade.zip`（SHA-1：`2AC42D9A11B67E8AF7B610AA59AADCF1BD5EDE3B`）；`Cointrazer.zip`（SHA-1：`9C0D839D1F3DA0577A123531E5B4503587D62229`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒官网搭建与定向引流

* **行为序列与强迫交互**：
  1. 攻击者成批次复制正版加密货币交易终端 Kattana 的官方网站布局，仅替换品牌名与图标，推出 Cointrazer、Cupatrade、Licatrade、Trezarus 等外观逼真的仿冒站点；早期变种则通过省略末尾字母的 `Stockfoli.app` 冒充股票软件 Stockfolio。
  2. 据 Kattana 于 2020 年 3 月发布的公开预警及 ESET 分析，攻击者疑似通过一对一私信定向接触交易员，诱导其访问虚假官网试用客户端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方发出的具体私信原话。

#### 阶段 2：有效签名套壳包分发与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 受害者点击虚假官网的下载按钮，获取包含恶意套壳应用包的 ZIP 压缩文件（如 `Licatrade.zip`、`Trial_Stockfoli.zip`）。
  2. 攻击者为每轮活动单独申请有效的 Apple Developer ID 证书并对整个应用包及内置资源签名（Cointrazer 样本在证书签发仅 15 分钟后即完成签名），使受害者解压启动时顺利通过 macOS Gatekeeper 校验，消除常规“未签名应用”安全警示。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面诱骗文案。

#### 阶段 3：正版前台掩护运行与后台静默驻留

* **行为序列与强迫交互**：
  1. 受害者双击运行客户端后，外层主程序立即拉起内置的正版 Stockfolio 或换皮版 Kattana 客户端，前台呈现完全正常的交易与看盘界面，使受害者毫无察觉。
  2. 与此同时，主程序在后台静默触发内嵌脚本，采集基础主机标识上报远程服务器，并尝试写入用户级 LaunchAgent 实现开机驻留及建立远程控制通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的具体界面话术。

#### 阶段 4：目标环境筛选、权限规避与资产窃取

* **行为序列与强迫交互**：
  1. 远程控制通道建立后，操作者根据回传信息人工筛选高价值目标，检测系统版本、硬件型号、周边无线网络、虚拟化环境及本地开发工具，以排除分析沙箱、蜜罐及高技术警惕人群。
  2. 在确认目标有价值后，攻击者将桌面截屏、浏览器 Cookie 与历史记录以及本地加密货币钱包文件打包外传；但在 macOS Catalina（10.15）及以上版本中，后台截取屏幕会强制触发系统级屏幕录制权限弹窗（易暴露交易软件异常索权），迫使攻击者在侦察环节对 Catalina 环境发出显著告警并规避直接截屏。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的具体诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **套壳封装与零篡改前端伪装**：样本通过外层 Swift 可执行文件包裹原始应用资源。针对基于 Electron 框架的 Kattana，对比 `app.asar` 发现攻击者仅替换品牌文本与图标资源，未改动核心交易逻辑或登录表单，以此降低安全分析与用户的怀疑。
* **证书滥用与签名周转策略**：各批次独立注册 Apple 开发者证书并对主程序及辅助脚本统一签名，绕过系统默认执行限制；厂商通报后 Apple 均予以吊销。
* **架构演化与持久化机制差异**：早期 `GMERA.A` 依赖多脚本协作、远程回传密钥解密载荷并包含暗网配置痕迹；后续 `GMERA.B` 与 Kattana 换皮变种转为更精简的远程终端控制加用户级 LaunchAgent 持久化架构（其中 Licatrade 变种因配置文件未遵循标准 Property List 格式导致持久化加载失败）。
* **反分析感知与系统权限边界**：操作者通过设备硬件特征、磁盘与显示配置、无线网络及已安装 IDE 列表识别虚拟化蜜罐与开发者主机。同时，ESET 实测表明 macOS Catalina 引入的屏幕录制显式用户授权机制有效阻断了静默截屏，验证了操作系统细粒度权限隔离（TCC）在抑制伪装应用越权采集方面的防御有效性。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mac Cryptocurrency Trading Application Rebranded and Bundled with GMERA Malware - ESET Research](https://www.eset.com/blog/en/research/mac-cryptocurrency-trading-application-rebranded-bundled-malware)
  * [Trojan.MacOS.GMERA Spoofs Stockfolio Trading App to Steal User Information - Trend Micro](https://www.trendmicro.com/en/research/19/i/mac-malware-that-spoofs-trading-app-steals-user-information-uploads-it-to-website.html)
