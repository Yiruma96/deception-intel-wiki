# [事件] Mac App Store清理工具Dr. Cleaner系列诱导用户在开放面板授权主目录越界打包上传浏览历史案

* **攻击类型**：官方应用商店系统工具越界隐私采集与未充分告知上传（合法安全厂商跨产品打包共用数据采集代码库，借清理、杀毒、解压、电池监控及文件关联工具诱导获取访问范围并静默上传浏览历史及已装应用清单）
* **活跃时间与地区**：`Open Any Files: RAR Support` 自 2017 年 12 月起被安全研究员向 Apple 举报；2018 年 9 月 7–10 日安全社区连续曝光后，`Dr. Cleaner`、`Dr. Antivirus`、`Open Any Files: RAR Support` 等被 Apple 从美区、英区等 Mac App Store 批量下架（含涉事虚假开发者账号） · 全球（Mac App Store） · 共波及 Trend Micro 旗下 6 款正式产品及关联的 `Open Any Files: RAR Support`，部分应用曾长期位居免费/推荐榜前列（`Dr. Cleaner` 曾获 MacWorld 专题推荐）
* **涉事软件与样本**：
  * **涉事应用矩阵**：`Dr Cleaner`、`Dr Cleaner Pro`、`Dr. Antivirus`、`Dr. Unarchiver`、`Dr. Battery`、`Duplicate Finder`（Trend Micro 官方调查确认共 6 款产品打包了同一采集模块），以及经由虚假开发者账号推广的 `Open Any Files: RAR Support`；
  * **开发者与归属**：`Trend Micro, Inc.`（东京上市网络安全企业）及其关联虚假开发者账号；
  * **外传服务器与路径**：Trend Micro 托管于美国 Amazon Web Services（AWS）的远端服务器（早期部分报道曾疑为发往中国，后由 Trend Micro 官方声明澄清为美国 AWS 服务器）；
  * **包名、签名与哈希**：两篇权威综述信源均未披露各涉事应用的 Bundle ID、签名证书细节及二进制 SHA-256/MD5 哈希（无本地样本归档）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方商店与安全品牌背书引流

* **行为序列与强迫交互**：
  1. 跨国安全厂商 Trend Micro 借助官方 Mac App Store 渠道、高知名度网络安全品牌背书以及媒体推荐（如 MacWorld 推荐 `Dr. Cleaner`），面向普通 Mac 用户分发系统清理、防病毒、解压及电池监测工具；同时通过虚假开发者账号上架 `Open Any Files: RAR Support` 进行关联导流。
  2. 2017 年 12 月起已有研究人员就 `Open Any Files` 异常行为向 Apple 举报，但截至 2018 年 9 月 8 日该系列多款产品仍在商店保持可下载状态。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * `Dr. Battery` 宣称仅提供 Mac 电池实时耗电监测并识别高耗能应用；`Dr. Cleaner`、`Dr. Antivirus`、`Dr. Unarchiver` 与 `Duplicate Finder` 分别以磁盘清理、防病毒查杀、压缩包解压与重复文件查重作为功能定位；`Open Any Files: RAR Support` 则宣称可接管并打开系统未关联类型的文档。

#### 阶段 2：安装启动与隐蔽权限获取（未见明确应用内告知）

* **行为序列与强迫交互**：
  1. 用户安装并运行上述受 Mac App Store 沙箱约束的应用；与同步曝光的 `Adware Doctor` 类似，应用在授权主目录（`~`）等文件系统范围后可越过原本的容器隔离边界。
  2. Trend Micro 事后在官方声明中称，数据收集已在最终用户许可协议（EULA）数据政策中列明且在安装期间向用户「醒目提示」；但 Malwarebytes 安全研究员 Thomas Reed 公开反驳称其专门检索了应用界面，并未发现任何应用内数据收集通知。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 厂商事后声明称在 EULA 数据收集政策及安装期间向用户提示了安全分析用途的数据收集，但安全研究员实地核查未发现应用内提供明确的数据采集告知；`Open Any Files: RAR Support` 还会借用户打开未关联文件的交互机会弹窗广告推销其他应用。

#### 阶段 3：越界搜刮多浏览器历史及已安装应用清单

* **行为序列与强迫交互**：
  1. 尽管电池监控（`Dr. Battery`）或压缩解压等非安全产品完全无需访问浏览器数据，共用同一公共代码库（`"common code libraries"`）的机制仍使上述 6 款 Trend Micro 应用触发浏览历史读取逻辑。
  2. 不同应用采集粒度略有差异：Trend Micro 官方确认其产品提取安装前 24 小时内的浏览器历史快照；社区核查指出 `Dr. Antivirus` 除浏览器历史外还收集所有已安装应用的详细清单，`Dr. Cleaner` 采集浏览器历史（不含应用清单），而 `Open Any Files: RAR Support` 则收集 Safari、Chrome、Firefox 浏览与搜索历史以及 Mac App Store 搜索历史。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：远端上传服务器与涉事应用批量下架

* **行为序列与强迫交互**：
  1. 应用将采集到的浏览历史快照与系统应用清单静默上传至 Trend Micro 管理控制的美国 AWS 服务器（`Open Any Files` 自 2017 年底至 2018 年连续数月向远端外传上述隐私数据）。
  2. 2018 年 9 月 7 日 `Dr. Cleaner` 被从 Mac App Store 移除，9 月 10 日 Apple 进一步将 `Dr. Antivirus`、`Open Any Files: RAR Support` 等批量下架并封禁关联虚假开发者账号；Trend Micro 随后宣布移除相关产品的浏览器数据采集功能并删除 AWS 服务器上的留存日志。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mac App Store Eavesdroppers: Dr. Cleaner, Dr. Unarchiver & Open Any Files Browser History Harvesting - Michael Tsai](https://mjtsai.com/blog/2018/09/07/a-deceitful-doctor-in-the-mac-app-store)
  * [App Store Eavesdroppers: How Sandboxed Mac Cleaners Abused User Directory Grants - The Eclectic Light Company](https://eclecticlight.co/2018/09/09/last-week-on-my-mac-app-store-eavesdroppers)
