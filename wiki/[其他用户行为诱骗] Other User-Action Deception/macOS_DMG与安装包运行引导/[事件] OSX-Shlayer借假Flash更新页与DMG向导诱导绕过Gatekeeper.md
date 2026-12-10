# [事件] OSX-Shlayer借假Flash更新页与DMG向导诱导绕过Gatekeeper

* **攻击类型**：高危权限诱导 · 假冒 Adobe Flash Player 更新页、DMG 向导诱导与假窗口遮挡劫持安装确认
* **活跃时间与地区**：2018 年 2 月（Intego 首次发现）至 2020 年 1 月（Securelist 发布 2018-02 至 2019-11 监测报告） · 全球范围（美国占 31%、德国 14%、法国 10%、英国 10%） · 2019 年每 10 台安装卡巴斯基 Mac 安全产品的终端中即有 1 台遭遇攻击，占 macOS 全平台威胁检测量的近 30%；累计捕获近 32,000 个恶意样本、143 个 C&C 域名、逾 1,000 个推广合作站点与逾 700 个过期重定向域名
* **涉事软件与样本**：
  * **恶意家族**：`OSX/Shlayer`（含 `.A` / `.B` / `.C` 及 Python 变体 `Trojan-Downloader.OSX.Shlayer.e`），二阶段载荷涵盖 `AdWare.OSX.Cimpli`、`OSX/MacOffers`（又名 `BundleMeUp` / `Mughthesec` / `Adload`）、`OSX/Bundlore`、`AdWare.OSX.Geonei`、`AdWare.OSX.Pirrit`
  * **伪装应用与劫持组件**：假冒 `Adobe Flash Player` 更新程序、合作应用诱饵 `"Any Search"`、恶意 Safari 扩展 `ManagementMark`（注入脚本 `script.js`）、PyInstaller 打包代理 `mitmdump`（流量处理脚本 `SearchSkilledData.py`）
  * **签名与开发者账号**：关联注册名 `"Harper Natalie"`、`"Murphy Rachel"`、`"Gennadiy Karshin"` 的 Apple Developer Program 账号
  * **分发域名与 C2**：`hxxp://80.82.77.84/.dmg`、`hxxp://sci-hub[.]tv`、`hxxp://kodak-world[.]com`、`yourreliablesite4content(.)bid`、`macfantsy(.)com`、`ponystudent(.)win`、`childrenlawyer(.)win`、`spoonstory(.)win`、`macinstallerinfo(.)com`、`macresourcescdn(.)com`；C&C 域名 `hxxp://api.typicalarchive[.]com`、`hxxp://api.entrycache[.]com`、`hxxp://api.macsmoments[.]com`；搜索劫持域名 `hxxp://lkysearchex41343-a.akamaihd[.]net/as?q=c`、`hxxp://lkysearchds3822-a.akamaihd[.]net`
  * **MD5 哈希**：`4d86ae25913374cfcb80a8d798b9016e`、`fa124ed3905a9075517f497531779f92`、`594aa050742406db04a8e07b5d247cdd`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：BT 资源站、影视直播推广与高权威平台外链引流

* **行为序列与强迫交互**：
  1. **BitTorrent 与盗版影视引流**：受害者在 BT 资源站点击磁力链接（magnet link），或点击搜索热门电视剧最新剧集、足球比赛直播的广告落地页，触发恶意重定向。
  2. **高权威平台过期域名劫持（`Shlayer.e` 链）**：攻击者通过文件推广联盟（按美国区安装量结算高额分成）运作，单一注册人批量抢注逾 700 个曾出现在 YouTube 视频简介与维基百科词条脚注中的过期域名，在原域名部署跳转脚本将访客导流至 Shlayer 下载页。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立引流话术（页面以视频资源、磁力链接与推广内容为入口触发跳转）。

#### 阶段 2：按浏览器定制假冒 Flash 更新页与下载指引

* **行为序列与强迫交互**：
  1. 落地页几乎全部采用英文界面，伪装为 `"Adobe Flash Player"` 更新提示页，并针对访客使用的浏览器动态切换视觉引导：若检测到 Firefox，页面弹出向上箭头直指浏览器工具栏下载图标；若检测到 Chrome，则在左下角弹出指引框指向新建下载项。
  2. 受害者按页面引导点击下载，获取伪装为 Flash 安装包的 `.dmg` 镜像（如 MD5 `4d86ae25913374cfcb80a8d798b9016e`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意落地页弹出伪造的 `"Flash Player"` 更新警告，并根据受害者所用浏览器（Firefox 工具栏顶部或 Chrome 窗口左下角）展示对应位置的箭头提示，引导点击并打开刚下载的更新安装包。

#### 阶段 3：DMG 向导诱导执行与假窗口遮挡劫持安装确认

* **行为序列与强迫交互**：
  1. **一阶段挂载执行**：受害者挂载 DMG 后，内部附带用户指引图（`"Shlayer user guide"`）引导运行表面为标准安装器的程序（实为已签名的 Bash 脚本或 Python 脚本）。
  2. **二阶段视觉遮挡强迫授权（`AdWare.OSX.Cimpli`）**：二阶段程序先以安装合作软件（如 `"Any Search"`）的正常向导界面示人，随后在后台触发系统级 Safari 扩展安装安全提示以及系统受信任根证书安装确认框，同时将自身伪造窗口精确覆盖在系统提示框上方，诱骗用户在不知情下点击确认按钮，从而完成恶意扩展与根证书授权。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 一阶段 DMG 向导提示用户运行伪装成安装向导的文件；二阶段 `Cimpli` 安装界面表面询问是否安装 `"Any Search"` 等合作应用，实质通过窗口叠加遮挡技术将真实系统安全确认按钮暴露给用户误点授权。

#### 阶段 4：多阶段载荷投放、HTTPS 代理劫持与搜索广告变现

* **行为序列与强迫交互**：
  1. 一阶段脚本收集用户与系统唯一标识及 macOS 版本，通过 `curl -f0L` 向 C2 发起 GET 请求拉取 ZIP 压缩包至临时目录，解压赋予执行权限后复制原 DMG 图标掩人耳目，调用系统 `open` 启动二阶段载荷并删除安装痕迹。
  2. 二阶段 `Cimpli` 植入 Safari 扩展 `ManagementMark`（向网页注入 `script.js`），同时释放 PyInstaller 打包的 `mitmdump` 并在受信任根证书配合下启动本地 SOCKS5 代理，通过 `SearchSkilledData.py` 劫持全机 HTTPS 搜索流量至远端广告域名；即使流量未走代理，扩展注入的 JS 亦会持续重定向用户搜索并注入广告。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **一阶段多态实现与反检测（Intego / Securelist）**：
  * 早期变体：`.A` 采用双份代码签名 Shell 脚本，`.B` 结合签名 Shell 脚本与未签名 Mach-O，`.C` 采用单份签名 Shell 脚本；部分变体还会检测本机 Mac 杀毒软件是否存在。
  * Python 变体（`Trojan-Downloader.OSX.Shlayer.e`）：安装包内含主脚本 `gjpWvvuUD847DzQPyBI` 与辅助加密脚本 `goQWAJdbnuv6`，通过 `getKey()` 基于系统时间生成移位密钥，调用 `encryptText`/`decryptText` 与 `encryptList`/`decryptList` 混淆字符串与配置；全家族普遍特征为使用 `curl -f0L` 静默跟随重定向拉取载荷（ZIP 释放可执行体 `84cd5bba3870` 后调用 `moveIcon` 与 `findVolumePath` 复制挂载卷图标再清理临时文件）。
* **二阶段流量劫持机制（Cimpli）**：
  * 结合浏览器扩展 `ManagementMark`（`script.js`）与 `mitmdump -s SearchSkilledData.py` 双通道拦截搜索请求，并将结果重定向至 `akamaihd[.]net` 下的劫持节点，同时借助前端假窗口叠加（UI Redressing）绕过用户对受信任证书与浏览器扩展权限的感知。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [OSX/Shlayer: New Mac malware comes out of its shell - Intego](https://www.intego.com/mac-security-blog/osxshlayer-new-mac-malware-comes-out-of-its-shell)
  * [Shlayer Trojan attacks one in ten macOS users - Securelist](https://securelist.com/shlayer-for-macos/95724)
