# [sample] LightSpy APT BrowserDelete.framework（Safari 历史/书签与通讯录反取证擦除插件实样）

* **攻击类型**：APT 移动间谍软件模块化组件 · iOS 动态框架反取证擦除与数据破坏插件（Post-Compromise Anti-Forensic & Destructive Wiper Framework）
* **活跃时间与地区**：2025-02-18 归档捕获 · 地区与受害数量/感染规模原文未披露（隶属 LightSpy iOS 模块化监控行动子样本）
* **涉事软件与样本**：伪装标识沿用 Xcode 示例包名 `com.example.BrowserDelete` · 恶意家族 `LightSpy` · 平台 `iOS`（`iphoneos14.3` / `MinimumOSVersion 12.1` / `arm64` / `DTXcode 1230`） · 归档文件名 `BrowserDelete.framework.zip`（81,971 字节，解包共 30 个成员，主 Mach-O `BrowserDelete` 伴随 `Headers/BrowserDelete.h` 与第三方日志库 `CocoaLumberjack` 头文件） · 样本 SHA-256：`1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7` · 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/LightSpy_1e7a99e06573_1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/LightSpy_1e7a99e065735a7f.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：核心植入与后台按需下发

* **行为序列与强迫交互**：
  1. 样本本身为面向植入后阶段（Post-Compromise）的独立 iOS `.framework` 动态插件，未在前端构造面向用户的诱导弹窗或交互界面。
  2. 在 LightSpy 核心完成前期水坑或漏洞链植入并执行监控任务后，若进入撤离或反取证阶段，由云端控制端向受控终端按需下发 `BrowserDelete.framework.zip` 模块。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：动态框架装载与占位标识伪装

* **行为序列与强迫交互**：
  1. 宿主植入体加载 `BrowserDelete.framework`，其 `Info.plist`（759 字节 `bplist00`）声明 `CFBundleIdentifier` 为 `com.example.BrowserDelete`，编译目标为 `iphoneos14.3`（`MinimumOSVersion 12.1`、`arm64`、`DTXcode 1230`）。
  2. 插件在归档中打包 `CocoaLumberjack` 第三方日志库头文件，作为常规框架依赖结构混入动态框架目录中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程指令接收与反取证擦除执行

* **行为序列与强迫交互**：
  1. 依据原归档样本报告记录，该插件与 LightSpy 其他插件共用统一命令分发与 JSON 消息回传契约（`execCmd:Argv:`、`getCmdTypeWithCmd:`、`getName`、`getPluginID`、`SendOverPackage:s:` 与 `+[Utils sendJsonMessage:withContent:]`）。
  2. 按远程指令触发破坏与反取证接口，分别对应擦除 Safari 浏览历史数据库 `History.db`（消除初始水坑 URL 溯源线索）、清空 Safari 书签、抹除通讯录联系人以及删除指定 App 与目录，并记录删前/删后数量校验回传结果（注：本地静态磁盘提取的明文字符串仅覆盖 `Info.plist` 与 `CocoaLumberjack` 头文件，`BrowserDelete` 主二进制未直接输出明文行为字符串）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **归档结构与 `Info.plist` 元数据**：
  * 磁盘实测归档大小 `81,971` 字节，解包共 `30` 个成员，包含 `BrowserDelete` 主二进制、`Headers/BrowserDelete.h` 与 `CocoaLumberjack` 头文件。
  * `Info.plist` 为 `bplist00` 格式（759 字节），声明 `CFBundleIdentifier = com.example.BrowserDelete`、`MinimumOSVersion = 12.1`、`DTXcode = 1230`、`iphoneos14.3` 与 `arm64` 架构字段。
* **报告记载的 Objective-C 插件契约与擦除接口**（源自原样本报告逆向记载）：
  * 反取证擦除方法：`-[BrowserDelete deleteSafariHistory:]`、`-[BrowserDelete deleteSafariBookMark]`、`-[BrowserDelete deleteContacts]`、`-[BrowserDelete deleteApp:]`、`-[BrowserDelete deleteDir:]`。
  * 配套日志格式化字符串：`%@ History db open failed`、`%@ contacts before/after delete %d`、`%@ safari bookmarks before/after delete %d`。
  * LightSpy 统一插件骨架接口：`execCmd:Argv:`、`getCmdTypeWithCmd:`、`getName`、`getPluginID`、`SendOverPackage:s:` 与 `+[Utils sendJsonMessage:withContent:]`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 原旧档案未附外链权威网页，归属父级事件档案：`wiki/[APT攻击] APT Campaigns/[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md`
* **真实下载样本**：
  * 完整 SHA-256：`1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/raw_archives/LightSpy_1e7a99e06573_1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/iOS/malicious_samples/payloads/LightSpy_1e7a99e065735a7f.zip`
  * 其他本地留存路径：[BrowserDelete.framework.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1e7a99e065735a7f/BrowserDelete.framework.zip) · [1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7.zip](file:///c:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%97%A0%E9%9A%9C%E7%A2%8D%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%E6%94%BB%E5%87%BB/datasets/mac/malware/malwarebazaar/1e7a99e065735a7f4c871b185c12a1328acea4233240e7642a08e0f1042a80c7.zip)
