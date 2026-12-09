# [事件] 假Mac杀毒恐吓弹窗诱导安装Advanced Mac Cleaner与付费订阅

* **攻击类型**：macOS 恐吓软件（Scareware）与潜在不受欢迎程序（PUP）捆绑分发 / 假冒软件更新木马投递（`OSX/Shlayer` 捆绑流氓系统优化器 `Advanced Mac Cleaner` 及 `MacKeeper` 激进广告）
* **活跃时间与地区**：2018 年 2 月 – 2018 年 4 月集中披露并持续变种演化 · 全球 macOS 用户群体（主要波及访问 BitTorrent 种子站及遭遇激进弹窗广告的桌面端用户） · 定量指标：Intego 披露 `Advanced Mac Cleaner` 每次开机自启并弹窗向用户索要高达 107 美元（`up to $107`）的清理修复费用；Malwarebytes 披露此类“系统优化器”普遍利用故意制造的误报（intentional false positives）诱导用户付费购买软件；Intego 与 Malwarebytes 同期证实至少存在多起 MacAdmins 社区反馈的配置描述文件（Configuration Profile）锁定浏览器劫持案例。
* **涉事软件与样本**：伪装入口为假冒 `Adobe Flash Player` 更新程序或付费软件破解补丁（Crack/Patch）的自挂载磁盘映像（`.dmg`）；投递器与恶意家族包括 `OSX/Shlayer`（Intego 检出为 `OSX/Shlayer.C`、Malwarebytes 报道为 Crossrider 新变种）、`Advanced Mac Cleaner`（Intego 检出为 `OSX/AMC.fs`、Malwarebytes 检出为 `PUP.Advanced Mac Cleaner`）、`MacKeeper`（Malwarebytes 检出为 `PUP.MacKeeper`）、`Chumsearch`（Intego 检出为 `OSX/Chumsearch`）、`MyMacUpdater`（Intego 检出为 `OSX/Bundlore`）、`MyShopCoupon+` 及 `mediaDownloader`；涉案诱导域名为 `chumsearch.com`（完整首页劫持 URL：`http://www.chumsearch.com/search/?asset=hp&wtguid=61409200915943979&wtsrc=5409&wtdt=042318&wtbr=1&wtpl=10.12.6&v=5.0`）；恶意配置描述文件标识为 `AdminPrefs`；无公开样本 SHA-256 哈希或本地实样归档。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：BitTorrent 假更新 / 破解包引流与激进广告诱捕

* **行为序列与强迫交互**：
  1. 攻击者一方面通过 BitTorrent 种子站点投放伪装成 `Adobe Flash Player` 更新包或付费软件破解补丁（Crack）的恶意安装包，另一方面配合激进弹窗广告（`PUP.MacKeeper` 等采用高强度广告推送手段）诱使 macOS 用户主动点击下载或触发站点自动下载。
  2. 用户下载后在本地获得一个自挂载磁盘映像（Self-mounting disk image），打开后弹出高度仿冒 `Adobe Flash Player` 安装器外观的窗口（实际上安装器包内夹带 `mm-install-macos.app` 等组件）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导选择“推荐安装”与管理员密码提权，全屏不可关闭遮罩强装捆绑件

* **行为序列与强迫交互**：
  1. 启动假冒安装器后，界面弹出与正版 `Adobe Flash Player` 协议截然不同的许可协议页，并提供两个安装选项：`Express (recommended)`（快速安装（推荐））与 `Custom Installation (expert)`（自定义安装（专家）），刻意用“推荐/专家”措辞引导用户跳过自定义勾选以隐瞒真实捆绑内容。
  2. 协议正文甚至无需向下滚动即可看到其指向 `Advanced Mac Cleaner` 而非 `Adobe Flash Player`，但安装器利用用户习惯性快速点击「OK」「Continue」「Agree」或「Accept >>」的操作惯性诱导授权。
  3. 用户点击 `Accept >>` 按钮后，安装器立即弹出系统管理员密码输入请求框；用户点击 `Ok` 授权后，安装窗口立即接管绝大部分屏幕区域，显示“请等待”进度条，且**该窗口无法被激活切换、无法拖动也无法关闭**，强迫用户等待后台静默拉取负载。
  4. 后台下载并植入多个组件：将 `Advanced Mac Cleaner`、`mediaDownloader`、`MyMacUpdater` 写入 `/Applications/` 目录，尝试安装 `Chumsearch Safari Extension` 与 `MyShopCoupon+`，并在桌面额外挂载一个真正的 `Adobe Flash Player` 安装器以掩人耳目。
* **真实诱骗原话 / 界面文案**：

> **【假冒安装器选项按钮与提权交互文案】**
> * `"Express (recommended)"`（快速安装（推荐））
> * `"Custom Installation (expert)"`（自定义安装（专家））
> * `"Accept >>"`（接受 >>）
> * `"Ok"`（确定）
>
> **【原文转述话术】**
> * 安装器在点击 `Ok` 后全屏铺开进度条窗口并提示用户请耐心等待（asking the user to please wait），且锁定界面使其无法被移动或关闭；协议页面刻意弱化显示真实指向 `Advanced Mac Cleaner` 的条款以诱导惯性点击。

#### 阶段 3：配置描述文件锁定浏览器主页与安装恶意扩展窃密

* **行为序列与强迫交互**：
  1. `OSX/Shlayer` 变种篡改 Safari 及 Chrome 等浏览器主页至 `http://www.chumsearch.com/search/?asset=hp&wtguid=61409200915943979&wtsrc=5409&wtdt=042318&wtbr=1&wtpl=10.12.6&v=5.0`，呈现一个粗劣仿冒 Google 搜索且内嵌第三方广告的劫持页 `Chumsearch`。
  2. 据 Thomas Reed 披露并经 MacAdmins Slack 社区案例印证，新变种还会安装名为 `AdminPrefs` 的 macOS 系统配置描述文件（Configuration Profile），强制接管 Safari 与 Chrome 的主页及「打开新窗口时」「打开新标签页时」设置，并锁定浏览器偏好设置使用户无法手动改回。
  3. 植入的 Safari/Chrome 扩展具备读取、修改和外传用户所访问网页全部内容的权限，可直接截获姓名、密码、电话号码、电子邮箱、信用卡详情、网银对账单及 Amazon 登录凭据等敏感数据。
* **真实诱骗原话 / 界面文案**：

> **【浏览器描述文件强制策略字段】**
> * `"Open new window with"`（打开新窗口时打开）
> * `"Open new tab with"`（打开新标签页时打开）
> * 配置文件标识：`AdminPrefs`（强制指向 `chumsearch.com`）

#### 阶段 4：开机自启弹出虚假全盘扫描面板，制造误报恐吓诱导购买 107 美元订阅

* **行为序列与强迫交互**：
  1. 借助写入启动项的持久化代理（`~/Library/LaunchAgents/com.pcv.hlpramcn.plist`），`Advanced Mac Cleaner` 在每次系统重启后自动弹出桌面仪表盘。
  2. 恐吓软件向用户展示看似专业的系统扫描器界面，利用故意制造的虚假阳性告警（Intentional false positives）夸大系统存在“大量问题”，制造系统严重受损的恐慌心理。
  3. 界面宣称修复全部问题的唯一途径是付费购买软件授权/清理服务，向受害者索要最高达 107 美元的订阅费用（`paying up to $107`），从而在用户虚假认知下完成商业变现与扣款收割。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Advanced Mac Cleaner` 扫描界面向用户展示“在您的 Mac 上发现大量问题（found a lot of issues on your Mac）”的虚假检测结果，并宣称修复所有这些问题的唯一方式是支付最高 107 美元（`paying up to $107`）购买其清理服务；Malwarebytes 披露此类“系统优化器”通过故意制造误报让用户相信系统存在故障，进而推销自称能清除这些问题的收费软件。

---

### 真实样本静态逆向与代码对抗特征

* **双重 Base64 编码隐藏投递路径**：Intego 分析指出，该 `OSX/Shlayer` 变种使用双重 Base64 编码调用安装程序路径以增加人工分析难度（虽不阻断自动化解码但迷惑人眼检索）：
  ```text
  原始编码字符串：
  "YlcwdGFXNXpkR0ZzYkMxdFlXTnZjeTVoY0hBdlEyOXVkR1Z1ZEhNdlRXRmpUMU12YlcwdGFXNXpkR0ZzYkMxdFlXTnZjd289Cg=="

  第一层 Base64 解码：
  bW0taW5zdGFsbC1tYWNvcy5hcHAvQ29udGVudHMvTWFjT1MvbW0taW5zdGFsbC1tYWNvcwo=

  第二层 Base64 解码（真实调用路径）：
  mm-install-macos.app/Contents/MacOS/mm-install-macos
  ```
* **持久化驻留与系统落盘组件清单**（Intego 实测检出与清除路径）：
  * 应用程序主体：`/Applications/Advanced Mac Cleaner`、`/Applications/MyMacUpdater`、`/Applications/MyShopcoupon`、`/Applications/mediaDownloader`
  * LaunchAgents 持久化自启项：`/Library/LaunchAgents/com.MyMacUpdater.agent.plist`、`/Library/LaunchAgents/com.MyShopcoupon.agent.plist`、`~/Library/LaunchAgents/com.pcv.hlpramcn.plist`
  * 浏览器扩展、动态库与配置目录：`~/Library/Safari/Extensions/Chumsearch+.safariextz`、`~/Library/Caches/com.apple.Safari/Extensions/Chumsearch+.safariextension`、`/myshopcoupon.safariextz`、`~/Library/Application Support/amc`、`/mm-plugin.dylib`
  * 系统级浏览器锁定：在「系统偏好设置 → 描述文件（Profiles）」中植入 `AdminPrefs` 配置描述文件，强制锁死 Safari 与 Chrome 首页及新标签页跳转规则。
* **权限与窗口交互对抗**：安装阶段渲染覆盖大面积屏幕且禁用激活、移动和关闭事件的阻塞进度窗；扩展阶段请求读取、修改与外传任意网页 DOM 数据的完整权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [PUP.Advanced Mac Cleaner - Malwarebytes Threat Alert](https://www.malwarebytes.com/blog/detections/pup-advanced-mac-cleaner)
  * [PUP.MacKeeper - Malwarebytes Threat Alert](https://www.malwarebytes.com/blog/detections/pup-mackeeper)
  * [New OSX/Shlayer Malware Variant Found Using a Dirty New Trick - Intego](https://www.intego.com/mac-security-blog/new-osxshlayer-malware-variant-found-using-a-dirty-new-trick)
