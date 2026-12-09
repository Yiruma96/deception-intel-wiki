# [事件] 犯罪团伙COOKIE SPIDER冒用正规电器商投放macOS刷新DNS排障搜索广告冲击300余家企业绕过Gatekeeper部署SHAMOS案

* **攻击类型**：搜索恶意广告（Malvertising）与终端单行命令诱骗（伪造 macOS 技术排障页/仿冒开源仓库诱导 Terminal 粘贴执行，绕过 Gatekeeper 部署窃密木马）
* **活跃时间与地区**：2025年6月–2025年8月（报告发布于 2025年8月20日；同类 Homebrew 恶意广告此前曾活跃于 2024年5月–2025年1月） · 美国、英国、日本、中国、哥伦比亚、加拿大、墨西哥、意大利等多国（避开俄罗斯及独联体国家 IP） · 波及规模：CrowdStrike Falcon 在超过 **300 个企业客户环境**中拦截该战役投放尝试。
* **涉事软件与样本**：
  * **威胁团伙与家族**：电子犯罪团伙 `COOKIE SPIDER`（以 MaaS 模式出租）；窃密木马 **`SHAMOS`**（`Atomic macOS Stealer / AMOS` 变种）；追加投递伪装 `Ledger Live` 钱包应用及僵尸网络模块。
  * **冒用身份与诱饵载体**：在 Google Ads 广告主资料中冒用一家澳大利亚合法电子产品零售商名称；后续延伸至恶意 GitHub 仓库（如仿冒终端工具 `iTerm2` 的 `https[:]//github[.]com/jeryrymoore/Iterm2`，以及号称免费下载的 macOS 视频剪辑、CAD、性能优化、AI 与语音听写工具）。
  * **恶意域名与投递 URL**：伪造 macOS 帮助站 `mac-safer[.]com`、`rescue-mac[.]com`；脚本托管地址 `https[:]//icloudservers[.]com/gm/install[.]sh`、`https[:]//macostutorial[.]com/iterm2/install[.]sh`；`SHAMOS` 载荷托管地址 `https[:]//icloudservers[.]com/gm/update`、`https[:]//macostutorial[.]com/iterm2/update`。
  * **SHA-256 哈希**：
    * 恶意 Bash 安装脚本：`231c4bf14c4145be77aa4fef36c208891d818983c520ba067dda62d3bbbf547f`、`eb7ede285aba687661ad13f22f8555aab186debbadf2c116251cb269e913ef68`
    * `SHAMOS` Mach-O 可执行文件：`4549e2599de3011973fde61052a55e5cdb770348876abc82de14c2d99575790f`、`b01c13969075974f555c8c88023f9abf891f72865ce07efbcee6c2d906d410d5`、`a4e47fd76dc8ed8e147ea81765edc32ed1e11cff27d138266e3770c7cf953322`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒用合法商户投放排障搜索广告与地理过滤

* **行为序列与强迫交互**：
  1. 攻击者盗用澳大利亚一家合法电子产品商店的身份信息注册/伪装 Google Ads 账户，定向竞价企业 Mac 用户常搜的系统排障关键词（典型如 `"macos flush resolver cache"`）。
  2. 广告面向美、英、日、中、加、墨、意、哥伦比亚等多国终端投放，同时遵循俄语地下论坛惯例屏蔽俄罗斯及独联体地区受害者。
  3. 2025 年 7–8 月，机会主义犯罪分子进一步扩展出仿冒 `iTerm2` 等开源工具的恶意 GitHub 仓库作为补充引流入口。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 借助搜索引擎置顶推广结果承接 `"macos flush resolver cache"`（刷新 macOS DNS 解析缓存）等排障检索，将落地页包装为 macOS 系统帮助指南（`mac-safer[.]com`、`rescue-mac[.]com`）。
> * 在后续恶意 GitHub 页面中宣称提供 `iTerm2`、视频剪辑、CAD、性能工具、AI 软件及听写软件的免费 macOS 安装教程。

#### 阶段 2：伪造技术帮助页诱导终端粘贴单行命令

* **行为序列与强迫交互**：
  1. 受害者点击赞助广告进入高仿 macOS 技术支持页面，页面给出伪造的故障修复步骤。
  2. 页面引导用户将一段伪装成系统修复/安装指令的单行命令复制、粘贴并直接运行在 macOS `Terminal` 中（对应初始访问与用户执行战术）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 伪造帮助页向受害者提供所谓的问题修复说明，明确指示受害者复制页面中的单行命令并粘贴至 macOS 终端（Terminal）中执行。

#### 阶段 3：口令套取与绕过 Gatekeeper 落地执行

* **行为序列与强迫交互**：
  1. 用户在终端运行诱导命令后，本地 Shell 从远端拉取阶段性安装脚本（部分战役采用 Base64 编码隐藏脚本下载 URL，部分采用明文 URL）。
  2. 该安装脚本在终端交互中捕获受害者的本地系统密码，随后向 `/tmp/` 目录下载 `SHAMOS` Mach-O 载荷。
  3. 脚本在本地清除文件扩展隔离属性并赋予可执行权限后直接启动载荷，由此绕过主要针对图形化下载安装包的 macOS Gatekeeper 校验机制（对应防御规避战术）。
* **真实诱骗原话 / 界面文案**：原文未披露安装脚本诱导输入密码时的逐字提示文案。

#### 阶段 4：敏感数据打包外传、持久化与二次载荷投放

* **行为序列与强迫交互**：
  1. `SHAMOS` 启动后先执行虚拟机与沙箱环境检测，确认处于真实主机后调用系统脚本接口检索磁盘中的敏感凭据与加密货币钱包文件。
  2. 载荷重点搜刮 macOS 钥匙串（Keychain）、Apple Notes 及浏览器凭据数据，打包为 `out.zip` 压缩文件后经 HTTP POST 外传。
  3. 攻击链同时向受害者主目录下载并隐藏部署伪造的 `Ledger Live` 钱包应用与僵尸网络模块；若受害者具备 `sudo` 权限，则向 `LaunchDaemons` 写入 `com.finder.helper.plist` 实现持久化控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **阶段化投递与混淆机制**：落地页提供的单行指令将脚本托管 URL 以 Base64 编码或明文形式传入下载解释流程，经由远程 Bash 脚本完成口令采集与二阶段 Mach-O 载荷拉取，降低静态内容特征暴露。
* **Gatekeeper 绕过与环境对抗**：载荷写入 `/tmp/` 后，通过清除扩展属性与修改执行位直接由终端拉起，规避面向常规 DMG/APP 下载的 Gatekeeper 拦截；运行前执行反虚拟机检测以对抗分析沙箱。
* **信息采集与持久化模式**：主载荷借助 AppleScript 接口执行主机侦察与钱包/钥匙串/浏览器凭据收集，并统一归档为 `out.zip` 外传；具备特权时通过 `com.finder.helper.plist` 建立守护进程持久化，并替换投放伪造硬件钱包管理软件。
* **防御检测要点**：端侧防线应重点监测包含远程拉取、属性清除与提权校验组合的脚本执行，关联 `/tmp/` 下未签名二进制派生的异常 `osascript` 调用，以及向外网上传 `out.zip` 类归档的异常出站请求。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Falcon Platform Prevents COOKIE SPIDER's SHAMOS Delivery via Fake 'macOS Flush Resolver Cache' Help Ads Across 300+ Environments - CrowdStrike](https://www.crowdstrike.com/en-us/blog/falcon-prevents-cookie-spider-shamos-delivery-macos)
* 同案合并归档补充哈希（源自合并前同实例条目 `[事件] Hive Pro剖析COOKIE SPIDER旗下SHAMOS macOS窃密行动（2025-08）：假排障支持站诱导单行终端命令去隔离绕过Gatekeeper并投放仿冒Ledger Live.md`）：`95b97a5da68fcb73c98cd9311c56747545db5260122ddf6fae7b152d3d802877`
* [New SHAMOS Stealer Exploits One-Line Commands on macOS - Hive Pro](https://www.hivepro.com/threat-advisory/new-shamos-stealer-exploits-one-line-commands-on-macos)
* 本地真实样本总库归档（SHA-256 `231c4bf14c4145be77aa4fef36c208891d818983c520ba067dda62d3bbbf547f`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/AmosStealer_231c4bf14c4145be77aa4fef36c208891d818983c520ba067dda62d3bbbf547f.zip`；静态特征：dscl_authonly, gatekeeper_xattr_strip
* 本地真实样本总库归档（SHA-256 `eb7ede285aba687661ad13f22f8555aab186debbadf2c116251cb269e913ef68`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_eb7ede285aba687661ad13f22f8555aab186debbadf2c116251cb269e913ef68.zip`；静态特征：dscl_authonly, gatekeeper_xattr_strip
