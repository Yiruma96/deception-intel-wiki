# [事件] OSAMiner捆绑盗版软件磁盘映像诱导运行只读编译态脚本隐蔽驻留挖矿案

* **攻击类型**：macOS 盗版软件捆绑投递 + 嵌套只读编译态 AppleScript（Run-Only AppleScript）持久化与隐蔽挖矿（`macOS.OSAMiner`）
* **活跃时间与地区**：2015 年起在野流传，2018 年与 2020 年经中文安全社区披露，2021 年 1 月由 SentinelLabs 首次完成静态反编译剖析 · 亚太（中国）及全球 · 家族持续活跃至少 5 年，原文未披露具体感染数量
* **涉事软件与样本**：
  * **木马化盗版应用包（2018 年变种）**：`Office4mac.app.zip`（伪装 MS Office，SHA-256: `35a83f2467d914d113f5430cdbede54ac96a212ed2b893ee9908e6b05c12b6f6`，SHA-1: `d760c99dec3efd98e3166881d327aa2f4a8735ef`）、`Install-LOL.app.zip`（伪装《英雄联盟》，SHA-256: `5619d101a7e554c4771935eb5d992b1a686d4f80a2740e8a8bb05b03a0d6dc2b`，SHA-1: `13382e8cb8edb9bfea40d2370fc97d0cbdbf61e7`）
  * **父级只读脚本与持久化项**：`~/Library/LaunchAgents/com.apple.4V.plist`（2020 年样本，另见 `com.apple.UV.plist`、`com.apple.00.plist`；SHA-256: `df550039acad9e637c7c3ec2a629abf8b3f35faca18e58d447f490cf23f114e8`）、`~/Library/LaunchAgents/com.apple.FY9.plist`（SHA-256: `9ad23b781a22085588dd32f5c0a1d7c5d2f6585b14f1369fd1ab056cb97b0702`；另见 `com.apple.HYQ.plist`、`com.apple.2KR.plist`、早期伪装名 `apple.Google` / `apple.Yahoo`）、2018 年主脚本 `main.scpt`（SHA-256: `b954af3ee83e5dd5b8c45268798f1f9f4b82ecb06f0b95bf8fb985f225c2b6af`）
  * **内嵌反分析与矿工载荷**：`~/Library/k.plist`（SHA-256: `f145fce4089360f1bc9f9fb7f95a8f202d5b840eac9baab9e72d8f4596772de9`；早期版 `001.plist` SHA-256: `ab4596d3f8347d447051eb4e4075e04c37ce161514b4ce3fae91010aac7ae97f`）、`~/Library/11.png`（`wodaywo.png`，SHA-256: `24cd2f6c4ad6411ff4cbb329c07dc21d699a7fb394147c8adf263873548f2dfd`；早期版 `ondayon.png` SHA-256: `f89205a8091584e1215cf33854ad764939008004a688b7e530b085e3230effce`）、`~/Library/Caches/com.apple.CM/ssl4.plist`（`XMR-STAK-RX` 门罗币矿工 Mach-O，SHA-256: `97febb1aa15ad7b1c321f056f7164526eb698297e0fea0c23bd127498ba3e9bb`；早期版 `ssl3.plist` SHA-256: `1ecbc4472bf90c657d4b27bcf3ca5f2ec2b43065282a8d57c9b86bdf213f77ed`）
  * **涉案域名与矿池**：`hxxp://www[.]budaybu10000[.]com:8080`、`hxxps://www[.]emoneyspace[.]com/wodaywo`、`hxxp://www[.]wodaywo65465182[.]com`、`hxxp://wodaywo.com[:]8080`；矿池地址 `wodaywo.com:8888`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗版办公与游戏破解包投递

* **行为序列与强迫交互**：
  1. 自 2015 年起，攻击者将木马化载荷捆绑至热门破解版软件与游戏安装包（如伪装微软 Office 的 `Office4mac.app.zip` 与伪装《英雄联盟》的 `Install-LOL.app.zip`），在第三方下载渠道诱导 macOS 用户下载并运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：释放嵌套只读脚本并建立 LaunchAgent 持久化

* **行为序列与强迫交互**：
  1. 木马化应用启动后，在 `~/Library/LaunchAgents/` 下写入伪装为系统配置文件扩展名的只读 AppleScript 父脚本 `com.apple.4V.plist`，并注册启动代理 `com.apple.FY9.plist`（设置 `RunAtLoad=true`，借由 `osascript` 调用执行该父脚本；早期 2018 年变种曾冒用 `apple.Google` 与 `apple.Yahoo` 命名）。
  2. 父脚本首先通过 `System Events` 校验根磁盘容量，随后从自身内嵌十六进制编码中提取第二个只读 AppleScript 写入 `~/Library/k.plist` 并通过 `osascript` 后台拉起，同时关闭 `Terminal` 窗口以抹除前台异常。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：LaunchAgent 配置文件 com.apple.FY9.plist 通过 osascript 调度执行伪装为 plist 的父级只读脚本](../../assets/report_screenshots/p1_perm/www-sentinelone-com-a6bb329125_5649caa6.png)

#### 阶段 3：公网网页拉取二阶段载荷与反分析强杀

* **行为序列与强迫交互**：
  1. 父脚本访问公开网页（如早期样本中的 `emoneyspace.com/wodaywo` 或 `budaybu10000.com:8080`），解析 HTML 源码中 `-=-=-=` 定界符包裹的真实载荷 URL，下载并保存为伪装图片 `~/Library/11.png` 后继续以 `osascript` 执行。
  2. 内嵌抗分析脚本 `k.plist` 借助 `System Events` 检测 `Activity Monitor.app`（活动监视器），同时扫描运行进程列表与 `/var/log/install.log`，发现系统监控及安全清理软件（含 `360`、`Keeper`、`MacMgr`、`Lemon`、`Malware`、`Avast`、`Avira`、`CleanMyMac`）即强制结束进程，阻止用户与研究人员察觉异常。
  3. 由于所有关键脚本均导出为只读编译态（Run-Only AppleScript），传统反编译命令与脚本编辑器均无法读取源码，导致该家族长达 5 年难以被静态剖析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（报告原图）：360 MeshFire 团队早期报告指出因只读脚本缺乏逆向手段而只能借助 fsmon 与 dtrace 观测行为](../../assets/report_screenshots/p1_perm/www-sentinelone-com-a6bb329125_69a8891d.png)

![阶段 3 实景（报告原图）：在脚本编辑器中打开样本 com.apple.XV.scpt 时系统提示文件存储为「仅运行」不可编辑而拒绝显示源码](../../assets/report_screenshots/p1_perm/www-sentinelone-com-a6bb329125_7b8b7ed8.png)

#### 阶段 4：硬件环境探测、防休眠与门罗币挖矿收割

* **行为序列与强迫交互**：
  1. 二阶段配置脚本 `~/Library/11.png` 先通过 `df` 校验磁盘空间并调用 `system_profiler` 检测 CPU 是否具备 4 核（规避部分低配虚拟机分析环境），随后调用内置 `caffeinate`（`-d`、`-i`、`-m`、`-s`）阻止 Mac 休眠。
  2. 受 macOS Mojave 10.14 TCC 对 `~/Library/Safari/` 的访问限制影响，新版样本将落地路径迁移至 `~/Library/Caches/com.apple.CM/`（`com.apple.` 加两位大写字母命名），释放 `config.txt`、`cpu.txt`、`pools.txt` 与压缩包 `ssl.zip`，解压出伪装为 `.plist` 的 Mach-O 矿工 `ssl4.plist`（基于开源 `XMR-STAK-RX`），连接 `wodaywo.com:8888` 持续挖矿门罗币。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多层嵌套 Run-Only 编译态格式对抗**：AppleScript 编译态二进制以 `FasdUAS`（十六进制 `46 61 73 64 55 41 53 20`）为文件头、以 `FADE DEAD`（`fa de de ad`）为结束标记；当以只读模式保存时，系统 `osadecompile` 会直接报错 `errOSASourceNotAvailable (-1756)`。2020 年样本进一步在父脚本内部以 UTF-16 十六进制形式嵌套第二份 Run-Only 脚本，SentinelLabs 结合 `applescript-disassembler` 与开源 `aevt_decompile`（配合 `StandardAdditions.sdef`、`SystemEvents.sdef`、`Terminal.sdef` 字典映射 Apple Event 编码）才首次还原完整逻辑。
* **自定义偏移解码器与核心 Handler 结构**：父脚本与子脚本共用了未调用编码函数 `e(_s)` 与解码函数 `d(_s)`（循环读取十六进制字节并减去偏移 `0x64` 还原 UTF-8 明文命令），另包含字符串切分函数 `r_t(t_t, s_s, r_s)` 及反监控进程查杀函数 `kPro`。
* **扩展名伪装与 TCC 目录规避策略**：整条攻击链持续使用 `.plist` 与 `.png` 作为 AppleScript 与 Mach-O 矿工的伪装后缀（如 `com.apple.4V.plist`、`k.plist`、`11.png`、`ssl4.plist`），并批量冒用 `com.apple.` 命名空间；针对 TCC 隐私目录加固，从早期的 `~/Library/Safari/` 主动迁移至 `~/Library/Caches/com.apple.<两位字母>/`。
* **端侧检测与防御要点**：识别非苹果官方签名进程调用 `osascript` 加载二进制 `FasdUAS` 载荷或伪装 `.plist`/`.png` 路径的脚本；拦截 `LaunchAgents` 下短随机两位后缀的 `com.apple.` 驻留项、异常 `caffeinate` 常驻及读取 `/var/log/install.log` 并批量结束安全与系统监控进程的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [FADE DEAD | Adventures in Reversing Malicious Run-Only AppleScripts - SentinelOne](https://www.sentinelone.com/labs/fade-dead-adventures-in-reversing-malicious-run-only-applescripts)
