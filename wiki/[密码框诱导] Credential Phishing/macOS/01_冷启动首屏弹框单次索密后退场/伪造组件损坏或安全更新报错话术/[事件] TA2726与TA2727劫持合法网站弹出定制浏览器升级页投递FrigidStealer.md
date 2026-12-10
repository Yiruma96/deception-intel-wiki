# [事件] TA2726与TA2727劫持合法网站弹出定制浏览器升级页投递FrigidStealer

* **攻击类型**：高危权限诱导 · 合法网站脚本注入（Web Inject）+ 虚假浏览器更新诱饵 + macOS Gatekeeper 社会工程绕过与凭据窃取
* **活跃时间与地区**：TA2726 至少自 2022 年 9 月活跃；相关基础设施自 2024 年 12 月启用，2025 年 1 月初及 1 月底集中投放 TA2727 活动，2025 年 2 月 18 日披露 · 北美（美加）分流至 TA569，法国、英国及北美以外多国分流至 TA2727 · 原文未披露具体感染数量与经济损失
* **涉事软件与样本**：威胁组织 `TA2726`（恶意 TDS 运营者，滥用 `Keitaro`）与 `TA2727`（虚假更新分发者），并联动 `TA569`（SocGholish/Gholoader）；核心恶意家族与样本 SHA-256：macOS 新型窃密木马 `FrigidStealer`（Go/WailsIO 编写、ad-hoc 自签名，Safari 主题 `e1202c017c76e06bfa201ad6eb824409c2529e887bdaf128fc364bdbc9e1e214`、Chrome 主题 `274efb6bb2f95deb7c7f8192919bf690d69c3f3a441c81fe2a24284d5f274973`，C2 `askforupdate[.]org`）、Windows 伪装 MSI（释放合法签名程序 `Rene.E Facebook Widget` 并借木马化 DLL 侧加载 `DOILoader`，进而加载 `Lumma Stealer` `fbccc8952710a8a50655f4fe3a880c8373411b7ec40e54aabd7eaff3f1d0137b` 或 `DeerStealer` `d34c95c0563c8a944a03ee1448f0084dfb94661c24e51c131541922ebd1a2c75`）、Android 银行木马 `Marcher`（`ca172f8d36326fc0b6adef9ea98784fd216c319754c5fc47aa91fce336c7d79a`）；核心分发域名包括 TA2726 TDS（`blackshelter[.]org`、`rednosehorse[.]com`）与 TA2727 诱饵域（`fastcloudcdn[.]com`、`deski[.]fastcloudcdn[.]com`、`slowlysmiling[.]fastcloudcdn[.]com`、`cloudfasterapp[.]com`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：入侵合法网站注入脚本与 TDS 地域终端分流

* **行为序列与强迫交互**：
  1. 受害者通过日常浏览或邮件中正常转发的链接，访问已被 TA2726 入侵并植入恶意 JavaScript 注入代码的合法网站。
  2. 恶意脚本将流量引导至 TA2726 运营的 Keitaro 流量分发系统（TDS），按访客地理位置、操作系统与浏览器 User-Agent 动态分流：美国与加拿大访客被导向 TA569（SocGholish），法国、英国及北美以外地区访客被重定向至 TA2727 控制的域名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：按浏览器定制虚假更新页与载荷下载

* **行为序列与强迫交互**：
  1. TA2727 依据访客终端与浏览器指纹渲染逼真的虚假浏览器更新页面（Windows 匹配 Microsoft Edge 或 Google Chrome，macOS 匹配 Safari 或 Google Chrome，Android 匹配移动端更新页）。
  2. 受害者点击页面中的 `"Update"` 按钮后，网页自动下发对应平台的恶意载荷（Windows 下发 MSI，macOS 下发匹配当前浏览器的 DMG 镜像，Android 下发 Marcher 安装包），并随即在页面展示分步安装指引。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼页面按钮与伪装程序名称】**
> * 下载按钮：`"Update"`（更新）
> * macOS 伪装安装器标题：`"Safari Updater"`（Safari 更新程序）、`"Google Chrome"`
>
> **【原文转述话术】**
> * 页面宣称用户当前浏览器需要更新，点击 `"Update"` 下载后继续呈现分步安装说明指引用户运行安装包。

#### 阶段 3：端内强迫交互拆解 Gatekeeper 与骗取开机密码

* **行为序列与强迫交互**：
  1. **macOS 路径（2025 年 1 月底活动）**：受害者挂载下载的 DMG 后，窗口呈现与所用浏览器一致的 Chrome 或 Safari 图标及图文说明，要求用户**右键点击图标并选择 `"Open"`（打开）**，借此人为绕过 macOS Gatekeeper 对未签名/未公证程序的拦截。
  2. 运行内嵌 Mach-O 可执行程序后，借 WailsIO 渲染高仿浏览器更新视图，并弹出仿冒系统偏好设置的 `"Safari Updater"` 密码确认框，诱导受害者输入 macOS 合法账户密码。
  3. **Windows 与 Android 路径**：Windows 受害者按页面步骤运行 MSI 安装包；Android 受害者按更新指引完成 `Marcher` 银行木马安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * macOS DMG 挂载窗口指引用户右键点击伪装浏览器更新图标并选择 `"Open"`（打开）以启动更新程序。
> * 伪装 `"Safari Updater"` 弹出仿冒系统偏好设置提示框，以完成安装为由要求用户输入合法系统密码。

#### 阶段 4：跨平台信息窃取与 C2 回传收割

* **行为序列与强迫交互**：
  1. **macOS（FrigidStealer）**：骗取密码后调用 AppleScript 与 `osascript`，搜刮浏览器 Cookie、桌面（Desktop）与文稿（Documents）中涉及密码材料或加密货币相关扩展名的文件以及全部 Apple Notes 备忘录内容，暂存至用户主目录后回传至 C2 `askforupdate[.]org`。
  2. **Windows（DOILoader → Lumma/DeerStealer）**：MSI 安装并启动合法签名软件 `Rene.E Facebook Widget`，由其侧加载木马化 DLL（DOILoader），进而解码运行捆绑 `.m4a` 文件中的 Lumma Stealer 或 DeerStealer 窃取凭据。
  3. **Android（Marcher）**：落地老牌安卓银行木马开展金融凭据盗窃。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **三段式 Web 注入与 TDS 协同**：将网站入侵注入（TA2726）、基于 Keitaro 的地理/UA 精细过滤分发（TA2726）与多平台定制载荷投递（TA569 / TA2727）分工运作，提升定向迷惑性与溯源难度。
* **macOS `FrigidStealer` 架构特征**：采用 Go 语言与 `WailsIO` 框架构建（借助浏览器渲染能力增强假更新界面可信度），二进制仅采用 ad-hoc 自签名，依赖诱导用户右键 `Open` 绕过 Gatekeeper，并借 `osascript` 与 AppleScript 完成密码诱导与本地敏感资产采集。
* **Windows DLL 侧加载与媒体文件隐藏**：利用合法签名应用 `Rene.E Facebook Widget` 侧加载被篡改的 DLL 载荷（DOILoader），将最终窃密木马编码藏匿于随附的 `.m4a` 音频文件中以规避静态检测。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Proofpoint: TA2726, TA2727 and New Mac Malware FrigidStealer](https://www.proofpoint.com/us/blog/threat-insight/update-fake-updates-two-new-actors-and-new-mac-malware)
