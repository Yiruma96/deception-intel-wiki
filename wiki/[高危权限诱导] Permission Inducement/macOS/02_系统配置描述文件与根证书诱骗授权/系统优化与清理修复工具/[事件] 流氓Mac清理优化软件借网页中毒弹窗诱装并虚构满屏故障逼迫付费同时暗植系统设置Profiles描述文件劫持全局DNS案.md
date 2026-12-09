# [事件] 流氓Mac清理优化软件借网页中毒弹窗诱装并虚构满屏故障逼迫付费同时暗植系统设置Profiles描述文件劫持全局DNS案

* **攻击类型**：macOS 恐吓软件（Scareware）假冒清理工具 · 浏览器劫持与系统级配置描述文件（Configuration Profile）滥用
* **活跃时间与地区**：2026 年 7 月（IT Cares 基于加拿大及北美一线远程清除实务更新汇总） · 全球个人 macOS 用户（尤其面向第三方下载站及恶意广告触达人群）
* **涉事软件与样本**：
  * **恶意/流氓载体**：假冒 Mac 清理优化软件（Fake "Mac Cleaner / Optimizer" Scareware）、第三方下载站捆绑安装器及伪装 `.dmg` / `.pkg` 安装包
  * **伴生浏览器扩展伪装名**：`"Search Helper"`、`"PDF Converter"`、`"Video Downloader Plus"`、`"coupon finder"` 等泛用工具名称
  * **滥用系统机制与持久点**：`System Settings > General > Login Items & Extensions`（登录项与后台扩展自启）、`System Settings > Privacy & Security > Profiles`（或 `General > VPN & Device Management`）中的未授权企业级配置描述文件（Configuration Profiles），以及 Gatekeeper 人工放行（右键「打开」/点击「允许」）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页恐吓弹窗与恶意广告引流

* **行为序列与强迫交互**：
  1. 受害者在浏览网页时触发恶意广告（Malvertising）、被入侵网站或捆绑下载站，浏览器弹出全屏恐吓警告框（常附带倒计时器或虚假技术支持电话），迎合“Mac 虽不易中传统病毒但会堆积垃圾变慢”的心理，宣称设备已严重中毒或堆积危险垃圾文件。
  2. 页面催促用户立即下载并运行所谓的 Mac 清理/优化工具（伪装 `.dmg` 或 `.pkg` 安装器）。
* **真实诱骗原话 / 界面文案**：

> **【网页恐吓弹窗核心文案】**
> * 弹窗警告：`"Your Mac is infected"`（您的 Mac 已感染病毒）
> * 【原文转述话术】：宣称 Mac 存在严重危险垃圾文件（`"junk"`）或已被感染（`"infected"`），催促用户立即拨打指定电话或下载清理优化软件处理。

#### 阶段 2：诱导人工绕过 Gatekeeper 并借虚假扫描逼迫付费

* **行为序列与强迫交互**：
  1. 由于 macOS Gatekeeper 默认拦截未签名或未经公证的应用，诱导页面指示受害者主动点击 `"Allow"`（允许）、`"Download"`（下载）、`"Install"`（安装）或右键选择 `"Open"`（打开），借用户自身授权绕过系统防护。
  2. 流氓清理软件启动后展示大量基本属于凭空捏造的告警扫描结果，持续施压诱导受害者付费购买所谓 `"Pro"` 专业版授权；同时将自身写入 `System Settings > General > Login Items & Extensions` 实现每次登录自动启动。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假清理软件界面展示危言耸听且大多系伪造的系统扫描故障结果，施压用户购买 `"Pro"` 授权以解锁清理功能。

#### 阶段 3：植入恶意浏览器扩展与系统设置配置描述文件（Profiles）

* **行为序列与强迫交互**：
  1. 除付费敲诈外，流氓清理工具本身往往进一步释放广告软件、伪装为搜索助手或 PDF/视频下载器的恶意浏览器扩展（安装于 Safari 或 Chrome）。
  2. 更隐蔽的是，安装流程滥用原本面向企业与学校 MDM 管控的 macOS 配置描述文件（Configuration Profile）机制，在 `System Settings > Privacy & Security > Profiles`（或 `General > VPN & Device Management`）中植入名称含糊、声称用于管理网络、DNS 或证书的未授权描述文件——该过程常无需像常规应用安装那样反复触发管理员密码提示，且绝大多数家庭用户从未检查过该面板。
* **真实诱骗原话 / 界面文案**：

> **【恶意配置描述文件与扩展伪装文案】**
> * 伴生扩展常见伪装名：`"Search Helper"`、`"PDF Converter"`、`"Video Downloader Plus"`、`"coupon finder"`
> * 描述文件伪装用途关键词：声称用于管理 `"network"`（网络）、`"DNS"` 或 `"certificate"`（证书）设置。

#### 阶段 4：全局 DNS / 代理劫持与持久化流量收割

* **行为序列与强迫交互**：
  1. 恶意配置描述文件从系统底层静默接管全局 DNS 解析、植入恶意根证书或篡改系统代理设置，强制劫持 Safari 与 Chrome 的默认主页、搜索引擎（指向充斥广告的所谓 `"safe search"` 或中介搜索页）及新标签页，导致正常输入网址或点击搜索结果被持续重定向至广告站或虚假技术支持页。
  2. 后台进程在无浏览器打开的情况下仍推送仿系统通知风格的弹窗广告，造成风扇异响、耗电骤增及整机卡顿；即便用户常规清理浏览器甚至卸载清理软件本体，只要未删除系统设置中的配置描述文件与登录项，劫持仍会持续存在。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How to Remove Scareware Cleaners and Unauthorized System Settings Configuration Profiles on Mac (2026 Guide) - IT Cares](https://itcares.ca/en/blog/remove-malware-spyware-mac-guide.html)
