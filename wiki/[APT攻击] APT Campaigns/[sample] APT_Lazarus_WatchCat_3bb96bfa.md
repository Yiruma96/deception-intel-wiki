# [sample] 朝鲜 Lazarus OSX.WatchCat macOS 轻量级后门植入体（Ad-Hoc 签名与 LaunchDaemons 常驻实样）

* **攻击类型**：APT 定向恶意软件投递（假加密货币应用外壳携带轻量原生 Mach-O 后门、LaunchDaemons 持久化与 `libcurl` HTTP C2 控制）
* **活跃时间与地区**：Objective-See 公开归档实样（关联 SentinelOne / Objective-See 披露的 Lazarus macOS 定向行动） · 主要面向加密货币行业与交易用户投递（原文未披露具体发案数量与受害人数）
* **涉事软件与样本**：核心后门载荷 `WatchCat`（归档内路径 `WatchCat/WatchCat`，66,848 字节 `x86_64` Mach-O，SHA-256：`3bb96bfaf492782b38985f4bd6b7e7f9dc22c1332b42bb74b16041298fd31f93`，Ad-Hoc 临时签名 `watchcat-55554944bdc1c0e9500333a1ae7998ec7158fe7d`，无开发者证书链）；配套说明文件 `readme.txt`（306 字节）；原始压缩归档 `WatchCat.zip`（压缩后 19,273 字节，标注 SHA-256：`2919072fee2918e0a5267a933b1175b7afa303e1ca92f0d27a1c55b33b1db067`）；持久化目标路径 `/Library/LaunchDaemons/%s`；恶意家族 `OSX.WatchCat`；本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.WatchCat_3bb96bfaf492_WatchCat.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.WatchCat_3bb96bfaf492782b.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装加密货币应用社工投递与入口

* **行为序列与强迫交互**：
  1. 在朝鲜 Lazarus 组织早期针对加密货币从业者的 macOS 行动中，攻击者以加密交易/行情相关应用为名义诱导目标下载并运行 `OSX.WatchCat` 载荷。
  2. 本地解包所得 `3bb96bfa_WatchCat` 为 66,848 字节的纯原生后端可执行体（归档压缩包体积为 19,273 字节，不含 Objective-C UI 类或 `Info.plist` / DMG 外壳），通常作为假交易应用内嵌或二阶段后门载荷被拉起。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Ad-Hoc 签名与高敏感 Entitlements 配置

* **行为序列与强迫交互**：
  1. 该二进制采用 Ad-Hoc 临时签名（`signing_id=watchcat-55554944bdc1c0e9500333a1ae7998ec7158fe7d`，无正式 Apple 开发者证书链）。
  2. 静态权限配置中嵌入 `com.apple.security.get-task-allow`、`com.apple.security.temporary-exception.files.absolute-path.read-only` 与 `com.apple.security.temporary-exception.mach-lookup.global-name` 三项权限键，以配合运行期文件读取及跨进程通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：LaunchDaemons 系统级持久化注册

* **行为序列与强迫交互**：
  1. 后门内置函数 `_InsertToLaunchDaemons` 与格式化路径 `/Library/LaunchDaemons/%s`，在获取相应写入权限后向系统级守护进程目录生成 plist 配置。
  2. 随后拼接执行 `launchctl load %s > /dev/null 2>&1 &`，在静默丢弃标准输出与错误输出的条件下加载 LaunchDaemon 服务，确保后门随系统常驻自启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：系统指纹采集、Safari UA 伪装通信与远程命令执行

* **行为序列与强迫交互**：
  1. 载荷通过 `sw_vers -productName` 命令采集宿主 macOS 产品名称信息，并导入 `_popen` 执行系统 Shell 命令。
  2. 同时导入 `_curl_easy_init`、`_curl_easy_setopt`、`_curl_easy_perform`、`_curl_easy_cleanup` 构成完整 `libcurl` HTTP 通信链路，请求头伪装为 Safari 浏览器 User-Agent（`Mac OS X 10_13_6 / Safari 605.1.15`），用于向运行时配置的控制端回连拉取指令或上传文件（静态明文字符串中未直接暴露 C2 URL）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 二进制与权限字符串静态取证（`3bb96bfa_WatchCat`，66,848 字节）**：
  * 文件头 magic 为 `cffaedfe`（64 位 `x86_64` Mach-O），无 Objective-C 类/方法表，也未包含界面弹窗字符串或明文 C2 域名。
  * 实测提取的核心符号、权限键与高价值字符串如下：

```text
# CodeDirectory 与 Entitlements
signing_id : watchcat-55554944bdc1c0e9500333a1ae7998ec7158fe7d (adhoc=true, certs=[])
entitlement: com.apple.security.get-task-allow
entitlement: com.apple.security.temporary-exception.files.absolute-path.read-only
entitlement: com.apple.security.temporary-exception.mach-lookup.global-name

# 持久化与系统侦察关键字符串 / 函数
_InsertToLaunchDaemons
/Library/LaunchDaemons/%s
launchctl load %s > /dev/null 2>&1 &
sw_vers -productName
Mac OS X 10_13_6 / Safari 605.1.15

# 导入网络与命令执行符号
_popen
_curl_easy_init / _curl_easy_setopt / _curl_easy_perform / _curl_easy_cleanup
```

* **静态对抗特征**：
  * **极简原生无 UI 载荷**：解包后仅 66,848 字节，剔除所有图形框架与 ObjC 类定义，将功能收束为 `libcurl` HTTP 通信、`_popen` 命令执行与 `LaunchDaemons` 持久化三个核心原语。
  * **HTTP 伪装与动态配置隐藏**：外联流量硬编码老版本 macOS Safari User-Agent 混入常规网页流量，同时不在二进制明文区存放 C2 URL，规避静态域名扫描。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Objective-See: WatchCat Analysis (blog_0x5F)](https://objective-see.com/blog/blog_0x5F.html#-watchcat)
  * [SentinelOne: Four Distinct Families of Lazarus Malware Target Apple's macOS Platform](https://www.sentinelone.com/blog/four-distinct-families-of-lazarus-malware-target-apples-macos-platform/)
  * [VirusTotal File Analysis: 3bb96bfaf492782b38985f4bd6b7e7f9dc22c1332b42bb74b16041298fd31f93](https://www.virustotal.com/gui/file/3bb96bfaf492782b38985f4bd6b7e7f9dc22c1332b42bb74b16041298fd31f93/)
  * 关联父级事件档案：`[APT] 朝鲜Lazarus与Slow Pisces跨代macOS行动（Dacls、WatchCat、GMERA、BotKing与RNStealer）.md`
* **真实下载样本**：
  * 来源池：Objective-See 公开恶意样本归档库（本地归档 `WatchCat.zip`，标注 SHA-256：`2919072fee2918e0a5267a933b1175b7afa303e1ca92f0d27a1c55b33b1db067`）
  * 核心样本 SHA-256：`3bb96bfaf492782b38985f4bd6b7e7f9dc22c1332b42bb74b16041298fd31f93`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.WatchCat_3bb96bfaf492_WatchCat.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.WatchCat_3bb96bfaf492782b.bin`
  * 语料库离线归档路径：[3bb96bfa_WatchCat](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3bb96bfaf492782b/inner_extracted/3bb96bfa_WatchCat)、[98320864_readme.txt](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3bb96bfaf492782b/inner_extracted/98320864_readme.txt)
