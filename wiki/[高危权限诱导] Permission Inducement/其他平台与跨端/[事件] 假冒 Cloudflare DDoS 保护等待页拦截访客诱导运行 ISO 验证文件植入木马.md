# [事件] 假冒 Cloudflare DDoS 保护等待页拦截访客诱导运行 ISO 验证文件植入木马

* **攻击类型**：高危权限与执行诱导 · 网站挂马伪造 Cloudflare DDoS 保护人机验证页诱骗下载挂载恶意 ISO 镜像（涉及初始访问与执行策略）
* **活跃时间与地区**：2022 年 8 月公开披露 · 全球范围访问被入侵 WordPress 网站的普通 Windows 访客；样本分析时在 VirusTotal 上已被 13 家安全厂商检出
* **涉事软件与样本**：伪装品牌为 Cloudflare DDoS Protection；被篡改载体为 WordPress 核心文件 `./wp-includes/js/jquery/jquery.min.js` 及活跃主题文件；恶意跳转与加载域名为 `adogeevent[.]com`（`/id`）、`confirmation-process[.]at`（`/fortest/parsez[.]php`）；载荷托管于奥地利免费文件共享服务 `free[.]files[.]cnow[.]at`；诱骗镜像文件名为 `security_install.iso`（代码中另存在已注释的备用 `.msi` 载荷引用）；投递恶意家族为 NetSupport RAT 与 RaccoonStealer（Malwarebytes 关联至 FakeUpdates/SocGholish 链路）；载荷 SHA-256：`4d24b359176389301c14a92607b5c26b8490c41e7e3a2abbc87510d1376f4a87`、`299472f1d7e227f31ef573758452e9a57da2e3f30f3160c340b09451b032f8f3`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：入侵 WordPress 站点并触发假冒 DDoS 保护拦截

* **行为序列与强迫交互**：
  1. 攻击者先行入侵大量 WordPress 网站，向网站核心脚本文件或当前启用主题文件注入外部恶意 JavaScript 引用。
  2. 普通访客正常浏览受害站点时，恶意脚本随即加载并弹出高仿的 Cloudflare DDoS 保护拦截页，利用网民对 WAF/CDN 浏览器检查的惯性信任降低戒心。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 页面伪装为 `"Cloudflare DDoS protection"`（Cloudflare DDoS 保护）拦截检查界面，提示访客必须完成安全验证才能继续访问目标网站。

#### 阶段 2：诱导下载伪装为安全验证程序的 ISO 镜像

* **行为序列与强迫交互**：
  1. 访客点击仿冒拦截页交互元素后，页面经由二跳恶意域名从第三方免费文件托管服务拉取名为 `security_install.iso` 的磁盘映像文件。
  2. 假页面将 `.iso` 文件包装为网站访问所需的「安全验证应用程序」，诱导访客下载至本地 Windows 终端。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假冒 DDoS 保护页要求访客下载名为 `security_install.iso` 的所谓安全应用程序，以完成后续身份核验。

#### 阶段 3：以“获取个人验证码”为由诱骗双击挂载并执行

* **行为序列与强迫交互**：
  1. 文件下载完成后，假页面随即弹出新一轮提示，要求访客在本地打开并运行刚下载的 `.iso` 文件，再将程序返回的个人验证码回填到网页输入框。
  2. Windows 系统双击 `.iso` 后自动挂载虚拟光驱，受害者点击其中伪装为可执行文件的快捷方式，实际触发恶意载荷运行；该镜像同时确实返回一个验证码，借此维系骗局真实感避免受害者察觉异常。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 下载完成后，页面进一步指示访客运行该文件，并将从中获取的 `"personal verification code"`（个人验证码）填回假冒验证页面以放行网站访问。

#### 阶段 4：静默植入远控与窃密木马并实施后续收割

* **行为序列与强迫交互**：
  1. ISO 内的伪装快捷方式借助同目录文本文件调用系统脚本引擎（PowerShell），在后台静默释放并安装 NetSupport RAT 远程控制木马及 RaccoonStealer 信息窃密木马。
  2. 攻击者获得宿主机完全控制权后，可按受害者价值进一步窃取社交媒体与网银凭据、评估内网环境以投递勒索软件，或将主机纳入恶意僵尸网络实施勒索与隐私窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多阶段分级投递架构**：被入侵 WordPress 站点仅植入极简动态脚本加载器，实际混淆载荷存放于一级域名 `adogeevent[.]com`，再由其跳转至二级域名 `confirmation-process[.]at` 传递来源站点参数并最终指向 `free[.]files[.]cnow[.]at` 托管的 ISO 文件，实现载体与基础设施解耦及快速轮换。
* **多格式载荷热备机制**：分析发现二跳投放脚本中除主用的 `security_install.iso` 外，还预留了已注释状态的 `.msi` 安装包链接，便于攻击者在安全厂商加强单类文件检出后迅速切换投递格式。
* **ISO 封装与“真验证码”社会工程闭环**：采用 ISO 镜像打包伪装快捷方式与辅助文本脚本以规避部分传统标记校验，并刻意在运行后输出可供回填的验证码，降低受害者中止交互或排查系统的概率。
* **架构级防御要点**：网站侧应强化后台强口令、2FA、WAF 防护与文件完整性监控；终端与浏览器侧应对任何以 DDoS/人机验证名义触发 `.iso`、`.msi` 或可执行文件下载及挂载运行的行为实施阻断与脚本限制。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake DDoS Pages On WordPress Sites Lead to Malicious Downloads - Sucuri Blog](https://blog.sucuri.net/2022/08/fake-ddos-pages-on-wordpress-lead-to-drive-by-downloads.html)
  * [Fake DDoS protection pages are delivering malware! - Help Net Security](https://www.helpnetsecurity.com/2022/08/22/fake-ddos-protection-malware)
