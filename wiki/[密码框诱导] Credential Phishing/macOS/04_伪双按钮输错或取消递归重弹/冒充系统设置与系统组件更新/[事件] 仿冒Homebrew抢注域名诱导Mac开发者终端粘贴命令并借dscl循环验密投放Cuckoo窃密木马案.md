# [事件] 仿冒Homebrew抢注域名诱导Mac开发者终端粘贴命令并借dscl循环验密投放Cuckoo窃密木马案

* **攻击类型**：高危权限诱导 / macOS ClickFix 终端粘贴诱骗与伪造系统凭据弹窗 / 窃密与远控一体化木马投放
* **活跃时间与地区**：2024 年 4 月至 2026 年 2 月 · 全球非独联体地区 macOS 开发者与普通用户（内置语言环境过滤，主动规避亚美尼亚、白俄罗斯、哈萨克斯坦、俄罗斯与乌克兰 5 国） · 2024 年 4 月 Kandji 与 Moonlock 首次曝光 Cuckoo 通过流媒体转换软件站点传播（彼时 VirusTotal 检出率为 28/66）；2025 年 7 月起攻击者陆续为仿冒 Homebrew 抢注集群签发 SSL 证书，2026 年 1 月注册 `homabrews[.]org` 并在 24 小时内触发 3 次钓鱼告警，Hunt.io 进一步通过特征检索发现 46–49 个同类 macOS ClickFix 恶意页面
* **涉事软件与样本**：
  * **Homebrew ClickFix 分支（Hunt.io，2026-02）**：高仿 `brew.sh` 官方安装页与伪装更新组件 `BrewUpdater`（持久化配置 `com.homebrew.brewupdater.plist`）；共享荷兰基础设施 `5.255.123[.]244`（AS60404）承载多个抢注域名，包括 `homabrews[.]org`（含 `raw.homabrews[.]org`）、`brewsh[.]cx`、`raw.brewsh[.]cx`、`brrewsh[.]org`、`brewshh[.]org`、`braw[.]sh`、`brew[.]lat`、`brew.pages[.]dev`，关联同类页面含 `bashbuddy-landing.pages[.]dev`、`brewmacos[.]com`、`www.nitrogen[.]lol`；样本 SHA-256 包括一阶段加载器 `f985cd667c77e7d99c1ac2ea9cb0861ded15e1c2d44e480cbd178ca8b2caae42` 与二阶段 Cuckoo Stealer `545dd5cba264bf242bc837330ca34247e202f7ac25f03eec63bf5842357519f1`
  * **流媒体转换器伪装分支（Kandji / Moonlock，2024-05）**：仿冒 Spotify/Apple/Amazon Music 音乐转换器及移动端数据恢复工具，涉事站点 `dumpmedia[.]com`、`tunesolo[.]com`、`fonedog[.]com`、`tunesfun[.]com`、`tunefab[.]com`（并借 Softonic、Softpedia、FileHippo 等第三方下载站扩散）；关联有效 Apple Developer ID 签名 `Yian Technology Shenzhen Co., Ltd (VRBJ4VRP)`；恶意家族均为 `Cuckoo Stealer`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：抢注高仿官网域名与搜索引擎 / 第三方站引流

* **行为序列与强迫交互**：
  1. **Homebrew 抢注链（2025-07 至 2026-02）**：攻击者利用省略字母、双写字符及更换顶级域等拼写抢注手法批量注册高仿 Homebrew 域名（如将 `homebrew` 缺省字母 `e` 构造为 `homabrews[.]org`，并专门建立 `raw.homabrews[.]org` 仿冒官方托管脚本的 `raw.githubusercontent.com` 路径），依托搜索投毒与恶意广告引导 Mac 开发者访问。
  2. **早期商业工具伪装链（2024-04 至 2024-05）**：攻击者运营外观正规的音乐转换与数据恢复站点（配备社交媒体账号、试用及客服页），借第三方软件下载目录扩大曝光，并利用有效苹果开发者证书签名降低系统安装阻力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段搜索广告或社媒导流帖的逐字文案。

![阶段 1 实景（报告原图）：Hunt.io 对抢注域名 homabrews.org 的注册与高危钓鱼风险监测信息（指向 5.255.123.244）](../../../../assets/report_screenshots/p1_perm/hunt-io-218591b7d6_e7b7dba9.png)

![阶段 1 实景（报告原图）：Hunt.io 钓鱼 URL 监测列表，显示含仿冒 GitHub 结构子域 raw.homabrews.org 在内的多条高仿入口](../../../../assets/report_screenshots/p1_perm/hunt-io-218591b7d6_f67aaa63.png)

#### 阶段 2：ClickFix 剪贴板投毒与开发者终端执行诱导

* **行为序列与强迫交互**：
  1. 受害者打开 `homabrews[.]org` 等假冒页面后，可见与官方 `brew.sh` 几乎完全一致的版式、配色与多语言切换控件，页面醒目展示看似常规的 Homebrew 单行终端安装命令。
  2. 页面提供的 `"Copy"` 复制按钮通过脚本将仅篡改了脚本托管域名的恶意安装指令写入剪贴板；由于 macOS 开发者已习惯复制并粘贴此类单行命令安装工具，受害者在快速浏览时难以察觉域名细微差异，随即亲手打开 Terminal 粘贴回车执行。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Homebrew 落地页核心操作文案（Hunt.io 披露）】**
> * `"Install Homebrew"`（安装 Homebrew）
> * `"Copy"` / `"Copy to clipboard"`（复制 / 复制到剪贴板）
>
> **【原文转述话术】**
> * 页面仿照 Homebrew 官方安装流程，指示用户复制展示的安装指令并粘贴至 macOS Terminal 中运行；仅将官方脚本主机替换为 `raw.homabrews[.]org` 等抢注子域。

#### 阶段 3：终端循环验密与伪造「系统设置」凭据弹窗诱骗

* **行为序列与强迫交互**：
  1. **终端循环验密（ClickFix 链）**：受害者粘贴执行后，被篡改的一阶段脚本在保留原有安装外观的同时，于终端内循环提示输入开机密码，并调用 macOS 目录服务（`dscl`）在本地静默核验凭据真伪；一旦输错便模仿系统 `sudo` 报错要求重试，直至截获 100% 有效的明文密码后才拉取二阶段二进制并传入编码后的凭据。
  2. **伪造系统授权弹窗（流媒体转换器链）**：在独立安装器变体中，恶意程序运行后会弹出伪装 macOS 系统需求的对话框索要本机密码，并对收集到的凭据进行有效性验证与提权利用，同时尝试获取 Finder、麦克风与下载目录访问权限。
* **真实诱骗原话 / 界面文案**：

> **【一阶段脚本仿冒 sudo 的终端密码重试提示（Hunt.io 披露）】**
> * `"Sorry, try again."`（抱歉，请重试。）
>
> **【Cuckoo 早期安装包伪造系统弹窗文案（Moonlock 披露）】**
> * `"macOS needs to access System Settings"`（macOS 需要访问系统设置）

#### 阶段 4：隐蔽驻留、静音监控与全量敏感资产收割

* **行为序列与强迫交互**：
  1. 二阶段 `Cuckoo Stealer` 落地后先剥离 macOS 下载隔离标记以规避后续执行告警，并校验系统区域设置（命中独联体 5 国语言环境则中止完整感染），随后在用户目录建立伪装为 Homebrew 更新服务的 LaunchAgent 持久化驻留。
  2. 在窃密与远控阶段，木马通过自动化脚本临时将系统静音并静默截屏以防提示音暴露，系统化收割主流浏览器（Chrome、Edge、Firefox、Opera、Safari、Thunderbird）保存的凭据与会话、浏览器钱包扩展及逾 20 款桌面/节点/硬件配套加密货币钱包数据、macOS 钥匙串（Keychain）、Apple Notes 备忘录、Discord 与 Telegram 会话、FileZilla/OpenVPN 配置、Steam 会话及桌面/文档目录敏感文件，经加密 HTTPS 通道回传并维持交互式远控及远程自毁能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **基于行为惯性的凭据闭环设计**：一阶段脚本直接寄生于原版 Homebrew 安装脚本框架内，借助 `dscl` 本地静默鉴权接口实现无标准认证日志留痕的死循环密码校验，消除传统钓鱼弹窗因受害者误输入假密码导致后续提权失败的问题。
* **多层次反分析与隐蔽通信**：二阶段载荷内置基于 `LANG` 变量的 5 国地理围栏过滤，对路径、端点与命令字符串实施基于索引轮转的自定义 XOR 混淆；C2 通信在 HTTPS 传输层之上叠加 X25519 椭圆曲线密钥交换与基于共享密钥派生的会话加密，并单独开设实时文件浏览与回传通道。
* **macOS 机制滥用与痕迹清理**：样本综合利用移除扩展隔离属性规避 Gatekeeper 复检、注册用户态 LaunchAgent（伪装 `BrewUpdater`）实现免高权持久化、借助 Finder 自动化脚本规避部分 TCC 文件访问提示、在数据外传前自动静音并在接收卸载指令后延迟自删安装目录与配置以减少取证残留。
* **端侧防御聚焦点**：针对此类利用开发者终端惯性的攻击，端侧检测应重点关联「浏览器剪贴板写入指向陌生域名的脚本下载指令并立即粘贴至终端」「非系统认证流程循环调用目录服务验密」以及「随后连续触发隔离属性剥离、未知 LaunchAgent 注册及批量访问 Keychain/Notes/钱包目录」的跨阶段行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake Homebrew Typosquats Deliver Cuckoo Stealer via ClickFix and dscl authonly Loop - Hunt.io](https://hunt.io/blog/fake-homebrew-clickfix-cuckoo-stealer-macos)
  * [Moonlock & SentinelOne Analysis: Cuckoo Stealer Fake System Settings Prompt & Spyware Capabilities](https://moonlock.com/macos-malware-spyware-and-stealer)
* 本地真实样本总库归档（SHA-256 `545dd5cba264bf242bc837330ca34247e202f7ac25f03eec63bf5842357519f1`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/AmosStealer_545dd5cba264bf242bc837330ca34247e202f7ac25f03eec63bf5842357519f1.zip`
