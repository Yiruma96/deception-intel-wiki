# [事件] Mac App Store付费榜首应用Adware Doctor借主目录开放面板授权绕过沙箱偷传Safari浏览历史案

* **攻击类型**：官方应用商店伪装清理工具与权限诱导窃密（借 `com.apple.security.files.user-selected.read-write` 权限诱导授予主目录 `~` 访问权，绕过 macOS App Sandbox 隔离打包上传浏览器与搜索历史）
* **活跃时间与地区**：前身 `Adware Medic` 于 2015–2016 年违规被下架后更名复活；2018 年 8 月 12 日由研究员 `@privacyis1st` 向 Apple 举报、8 月 20 日公开 PoC，2018 年 9 月 7 日 Objective-See 发布分析后于同日被 Apple 从 Mac App Store 下架 · 全球（Mac App Store） · 定价 4.99 美元，高居 Mac App Store 付费总榜第 4 名及「Paid Utilities（付费工具）」分类第 1 名，单次测试样本外传压缩包 `history.zip` 体积为 15,810 字节，商店页存在大量疑似刷量虚假好评
* **涉事软件与样本**：
  * **涉事应用与标识**：`Adware Doctor`（商店展示名 `Adware Doctor:Anti Malware`，前身为仿冒 Malwarebytes `AdwareMedic` 的 `Adware Medic`），沙盒容器与包标识 `com.yelab.Browser-Sweeper`，网络 User-Agent `Adware%20Doctor/1026 CFNetwork/902.1 Darwin/17.7.0 (x86_64)`；
  * **开发者与签名**：`Yongming Zhang`（`YONGMING ZHANG`），经 Apple Mac App Store 官方合法签名；
  * **高危权限**：`com.apple.security.files.user-selected.read-write`（用户选定文件读写权）；
  * **远端服务器与接口**：`adwareres.securemacos.com`（`/AdwareDoctor/master.1.5.5.js`、`/AdwareDoctor/config1.5.0.js`、`/patten/file201808243.db`）、`adscan.yelabapp.com`（数据回传接口 `POST /1/checkadware`）、`www.yelabapp.com/1/`、`www.adwaredoctor.com/adware-doctor-faq/`；
  * **样本哈希**：原文未披露应用二进制的 SHA-256/MD5 哈希（无本地样本归档）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商店榜单占位与仿冒引流

* **行为序列与强迫交互**：
  1. 开发者先以仿冒 Malwarebytes 知名工具 `AdwareMedic` 的名称 `Adware Medic` 上架，2015–2016 年间因滥用 AppleScript 违规提权被举报下架后，随即更名为 `Adware Doctor` 重新上架。
  2. 借助疑似刷量获得的虚假五星评价冲至 Mac App Store 付费总榜第 4 名（登上苹果官网首页推荐）及付费工具榜第 1 名，吸引用户以 4.99 美元购买下载。
* **真实诱骗原话 / 界面文案**：

> **【商店应用展示名称与宣传文案（原文节选）】**
> * `"Adware Doctor:Anti Ma..."`（应用名称：Adware Doctor: Anti Malware）
> * `"best app"`（商店介绍宣称其为清除常见 Mac 广告软件威胁的「最佳应用」）

![阶段 1 实景（报告原图）：Apple 官方 Mac App Store 网页付费应用榜第 4 名展示页面，显示 Adware Doctor 及其开发者 YONGMING ZHANG](../../../../assets/report_screenshots/p1_perm/objective-see-org-7f92e2ffc2_708f30a6.png)

#### 阶段 2：借全盘查杀名义诱导授予主目录读写权

* **行为序列与强迫交互**：
  1. 应用启动后向 `adwareres.securemacos.com` 拉取 JSON 配置并加载解密后的广告软件特征库（含 `Adware.MAC.Pirrit` 等真实特征），营造正常安全工具假象。
  2. 首次运行或点击界面 `"Clean"` 按钮前，应用调用 `-[MainWindowController showFileAccess]` 检查对用户真实主目录（`~`）的访问权，触发系统文件开放面板默认定位到用户根目录 `/Users/<user>`，诱导用户点击 `"Allow"`（允许），从而通过 `com.apple.security.files.user-selected.read-write` 权限获得对整个个人主目录下所有文件的读写权。
* **真实诱骗原话 / 界面文案**：

> **【应用界面按钮与授权交互（原文节选）】**
> * `"Clean"`（主界面清理扫描按钮）
> * `"Allow"`（系统目录授权面板确认按钮）
>
> **【原文转述话术】**
> * 首次运行并准备执行广告软件扫描清理时，应用以扫描恶意文件需要文件权限为由请求用户授予对个人主目录（`~`）及其下全部文件目录的访问权限。

#### 阶段 3：跨沙箱搜刮浏览器历史、App Store 搜索与系统信息

* **行为序列与强迫交互**：
  1. 获得主目录授权后，应用调用 `ACEAdwareCleaner` 类下的系列采集方法，遍历并读取原本应受沙箱隔离的敏感隐私数据库与系统目录，包括 Safari `History.db`、Chrome `History`、Firefox `places.sqlite`、App Store `WebKitCache` 搜索记录以及 `CallHistoryTransactions` / `CallHistoryDB` 与已安装应用、启动项列表。
  2. 由于 macOS 沙箱阻断直接执行 `/bin/ps`（返回 `Operation not permitted`），应用转而调用底层系统接口绕过沙箱限制枚举全部正在运行的进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：加密打包外传与远端回传

* **行为序列与强迫交互**：
  1. 应用将收集到的 `appstoreHistory`、`safariHistory`、`chromeHistory`、`firefoxHistory` 与系统进程快照 `psCommonInfo` 写入沙盒容器 `history` 目录，并打包压缩为带硬编码口令保护的 `history.zip`。
  2. 随后连同用户 `Downloads` 目录中 `.dmg`/`.pkg` 软件下载源 URL 清单的 JSON 数据，通过 `POST /1/checkadware` 接口（`multipart/form-data`）上传至远端服务器 `adscan.yelabapp.com`（截至博客发布前夕该子域临时下线，但商店在架版本仍在本地持续收集并尝试上传）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征
* **沙箱目录权限诱导机制**：应用仅申报合法的 `com.apple.security.files.user-selected.read-write` 权限，在 `-[MainWindowController showFileAccess]` 中借助 `+[BSUtil realHomeDirectory]` 与 `-[AppSandboxFileAccess hasAccessPremisionPath:]` 引导用户在开放面板对整个主目录 `/Users/<user>` 授权，借单一用户确认突破对浏览器等敏感数据的沙箱访问限制。
* **绕过沙箱进程枚举限制**：`+[ACECommon collectProcessList]` 尝试通过 `NSConcreteTask` 执行系统 `ps` 命令被沙箱拦截后，回退调用 `+[ACECommon collectProcessList2]`，内部通过 `sub_1000519ad`（对应 Apple QA1123 的 `GetBSDProcessList` 实现）调用 `sysctl`（`CTL_KERN` / `KERN_PROC` / `KERN_PROC_ALL`）并结合 `proc_pidpath` 完成全量进程枚举。
* **多源隐私采集与打包外传结构**：`ACEAdwareCleaner` 类的 `collectPSCommonInfoToFile:`、`collectSafariHistoryToFile:`、`collectChromeHistoryToFile:`、`collectFirefoxHistoryToFile:` 与 `collectAppStoreHistoryToFile:` 分别解析 SQLite 历史库及提取 `search.itunes.apple.com` 缓存查询词；外传前使用硬编码口令 `webtool` 生成 `history.zip` 并经 `sendPostRequestWithSuffix:@"checkadware"` 上传。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [A Deceitful 'Doctor' in the Mac App Store: Adware Doctor Steals Browsing History](https://objective-see.org/blog/blog_0x37.html)
