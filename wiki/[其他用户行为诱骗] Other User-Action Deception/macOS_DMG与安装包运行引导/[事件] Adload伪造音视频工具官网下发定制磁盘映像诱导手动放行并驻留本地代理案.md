# [事件] Adload伪造音视频工具官网下发定制磁盘映像诱导手动放行并驻留本地代理案

* **攻击类型**：macOS 恶意广告软件（Adware）/ 特洛伊木马化安装包（Trojanized Applications） · 假冒音视频组件与免费/破解资源诱导下载 + 指导绕过 Gatekeeper/XProtect 手动放行 + 多语言变种（`System_Service`、Go/Rload、Kotlin）隐藏驻留与本地代理流量劫持
* **活跃时间与地区**：最早自 2016–2017 年末起持续活跃，截至 2021 年第 4 季度至 2022 年初仍为 macOS 实网感染占比最高的恶意广告家族（2026 年 7 月 SentinelLabs 持续追踪其演进） · 全球范围（广泛波及个人与企业环境 macOS 设备；关联协同感染家族包括 Mughthesec、SurfBuyer、Souter、MyShopcoupon、MMInstall、MMProt 等）
* **涉事软件与样本**：伪装载体（假冒 `Flash Player` 或媒体播放器组件、免费内容、破解应用及“特惠优惠”特洛伊木马化安装包） · 变种路径与命名（`System_Service` 变种如 `com.SkilledObject.service`、`com.SkilledUnit.service`、`com.ElementaryType.system`、`com.AdvancedRecord`、`com.NetDataSearch`；Go 变种 `Rload/Lador`；Kotlin 变种；`SearchQuest` / `SearchDaemon` / `Lookup` 变种如 `OdysseusLookupDaemon`、`ExpertLookupEngineDaemon`、`ApolloSearchDaemon`、`GlobalToolboxSearchDaemon`） · 回连域名模式（Kotlin 变种 C2：`http://m.originalrotator.com/ktl/uba?ral=`、`http://m.bufferrecord.com/ktl/uba?ral=`） · 代理与浏览器劫持组件（`/var/root/.mitmproxy`、`localhost:8080` SOCKS5 代理、`AnySearch`、`SearchIt` 扩展） · 原文未披露具体样本 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：免费/破解诱饵与诈骗页诱导下载未签名音视频工具

* **行为序列与强迫交互**：
  1. 攻击者以免费内容、破解软件（cracked apps）、“特惠活动”（special deals）为诱饵，或将受害者重定向至诈骗页面，声称缺少必需的 `Flash Player` 或其他音视频播放器组件。
  2. 诱骗页面向受害者下发未经 Apple 合法签名的特洛伊木马化安装程序（同时在安装阶段侦测受害者所在地理位置、设备型号、操作系统版本与语言设置以动态适配载荷）。
  3. 针对少数看似征求“用户同意”的安装器，其授权同意界面本身也带有高度误导性或强迫性，诱使受害者在未充分知情的情况下继续推进安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗网站通过跳转诱使 macOS 用户下载所谓“必需的（`"needed"`）” `"Flash Player"` 或其他媒体播放器组件；更广义的广告软件载体则以免费内容、破解应用与“特惠优惠（`"special deals"`）”包装特洛伊木马化安装程序，即便展示用户同意流程也具有明显误导性或强制性。

#### 阶段 2：图文指引绕过 Gatekeeper/XProtect 手动放行并骗取管理员口令

* **行为序列与强迫交互**：
  1. 由于下发的音视频工具或更新器通常未签名，触发 macOS Gatekeeper 与 XProtect 防护拦截。
  2. 诈骗分发页面主动向受害者提供绕过引导说明，指导其通过手动操作强制放行打开未签名程序，从而绕过 Apple 内置拦截机制。
  3. 程序获得运行权限后弹出系统授权对话框，向受害者索取 macOS 管理员密码以获取跨用户域和系统域的写入权限。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * SentinelLabs 报告指出，此类未签名安装程序会在分发环节向用户提供明确的操作指引，引导其手动绕过 Apple 内置的 Gatekeeper 与 XProtect 安全保护打开应用，并在运行时弹出授权框索要管理员密码。

#### 阶段 3：跨路径多语言载荷释放与多层持久化驻留

* **行为序列与强迫交互**：
  1. 恶意安装器首先在 `/tmp/` 目录下释放以 `php` 开头加 6 位字母数字命名的 Mach-O 可执行文件（如 `/tmp/phpO9PLui`、`/tmp/phpwzmOLI` 等）作为过渡执行体。
  2. 获得权限后，根据不同战役版本在用户或系统 `Library/Application Support` 下构建高度隐蔽的持久化目录（如以 19 位以上数字命名的隐藏点目录、Go 语言 `Rload/Lador` 的纯数字二进制文件名，或 Kotlin 变种的双段隐藏 UUID 路径）。
  3. 在典型部署（如 `SearchQuest` 等命名系列）中，同步写入 1 个用户 LaunchAgent、2 个系统 LaunchDaemons 与每 2 小时 30 分钟触发一次、调用 `JavaScriptCore` 框架的 Cronjob 定时任务，形成抗查杀互拉体系。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：本地 `mitmproxy` / SOCKS5 代理驻留与恶意 C2 回连劫持流量

* **行为序列与强迫交互**：
  1. 恶意守护进程在 `/var/root/` 等特权隐藏目录启动 Python 中间人代理脚本并释放 `/var/root/.mitmproxy` 证书目录，同时在系统网络设置中启用跨重启持久化的 `localhost:8080` 本地 SOCKS5 代理，拦截并重定向浏览器流量。
  2. Kotlin 变种主动向外网服务端（如 `http://m.originalrotator.com/ktl/uba?ral=`、`http://m.bufferrecord.com/ktl/uba?ral=`）发起回连请求，回传环境指纹并拉取定制广告载荷。
  3. 部分变种还会安装锁定浏览器设置的系统配置描述文件、注入 `AnySearch` / `SearchIt` 等浏览器扩展、篡改 `sudoers` 或写入 SSH `known_hosts` 密钥，同时联动下载其他 PPI 推广包与广告软件持续变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Adload 四大主要变种的磁盘与网络狩猎正则（SentinelLabs 2022 报告披露）**：
  1. **`System_Service` 战役（2021 Q4–2022 初最活跃）**：
     ```regex
     .*/Library\/Application Support\/\.[0-9]{19,}\/(Services|System)/com\.\w+\.(service|system)\/\w+\.(service|system)
     ```
     典型落地样本路径：
     ```text
     ~/Library/Application Support/.15314127506195013446/Services/com.SkilledObject.service/SkilledObject.service
     ~/Library/Application Support/.16951906660859967924/Services/com.SkilledUnit.service/SkilledUnit.service
     /Library/Application Support/.2301650498054541179/System/com.ElementaryType.system/ElementaryType.system
     ```
     （早先同类路径不含隐藏数字父目录与 `Services/System` 层级，如 `~/Library/Application Support/com.AdvancedRecord/AdvancedRecord`、`~/Library/Application Support/com.NetDataSearch/NetDataSearch`。）
  2. **Go 语言变种（又称 `Rload` / `Lador`，2021 年末大量出现）**：
     ```regex
     Library/Application\ Support/com\.\d{19,}\.[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/_\d{19,21}
     ```
     典型落地样本路径（可执行文件名仅含下划线与纯数字）：
     ```text
     /Library/Application Support/com.11592658482052096796.D18B18A4-7ED8-434B-B3A1-6F109CA25EB5/_14139136474173706141
     /Library/Application Support/com.2718493167946217159.4E41C598-9C07-4446-96A4-CE22A41B6BF1/_5214250257291383846
     ```
  3. **Kotlin 语言变种与 C2 请求特征**：
     ```regex
     /Library/Application\ Support/\.[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/\.[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}
     ```
     典型落地样本路径：
     ```text
     ~/Library/Application Support/.6BA27F8C-697E-4A94-B97C-A0E6AC13F210/.54DA7A17-F1DC-477C-BB31-485FEAC29FE2
     ~/Library/Application Support/.399CEC38-2BB0-4263-8232-4CCAC933C9E2/.CB273BA5-3138-4274-8C61-B2CBA0F1B671
     ```
     对应服务端通信 URL 模式（域名采用双词组合仿冒正常系统名称）：
     ```regex
     http://m\..*\.com/ktl/uba\?ral=
     ```
     已观测实例：`http://m.originalrotator.com/ktl/uba?ral=`、`http://m.bufferrecord.com/ktl/uba?ral=`。
  4. **`/tmp/php*` Mach-O 与早期 `Lookup` / `SearchDaemon` 命名变种**：
     - 临时目录释放模式 `/tmp/php\w{6}`（与 MaxOfferDeal/Genieo 生成 `.plist` 不同，Adload 该路径固定为 Mach-O 可执行文件）：`/tmp/phpO9PLui`、`/tmp/phpwzmOLI`、`/tmp/phpZOfJhD`、`/tmp/php6wmXLq`。
     - 早期命名实例：`/Library/Application Support/com.OdysseusLookupDaemon/OdysseusLookup`、`/Library/Application Support/com.ExpertLookupEngineDaemon/ExpertLookupEngine`、`/Library/Application Support/com.ApolloSearchDaemon/ApolloSearch`、`/Library/Application Support/com.GlobalToolboxSearchDaemon/GlobalToolboxSearch`。
* **本地代理驻留与静态规避特征**：
  - 典型中间人代理启动指令：`/var/root/.SearchQuest/SearchQuest --mode socks5 --showhost -q -s /var/root/.SearchQuest/SearchQuest.py`，配合 `/var/root/.mitmproxy` 与持久化 `localhost:8080` SOCKS 代理劫持流量。
  - 通过重构移除 Apple XProtect 规则依赖的字符串 `getSafariVersion` 与 `fallback` 子串，同时保持近似文件体积与差异化哈希，规避静态特征查杀。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How AdLoad macOS Malware Continues to Adapt & Evade - SentinelOne](https://www.sentinelone.com/labs/how-adload-macos-malware-continues-to-adapt-evade)
  * [A Threat Hunter's Guide to the Mac's Most Prevalent Adware Infections 2022 - SentinelOne](https://www.sentinelone.com/labs/a-threat-hunters-guide-to-the-macs-most-prevalent-adware-infections-2022)
