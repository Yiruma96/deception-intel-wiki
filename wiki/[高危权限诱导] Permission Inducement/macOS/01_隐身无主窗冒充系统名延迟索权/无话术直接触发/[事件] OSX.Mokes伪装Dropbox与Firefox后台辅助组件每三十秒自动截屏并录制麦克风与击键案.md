# [事件] OSX.Mokes伪装Dropbox与Firefox后台辅助组件每三十秒自动截屏并录制麦克风与击键案

* **攻击类型**：高危权限诱导 · 系统/主流软件后台组件名仿冒驻留 + 周期性全屏截屏与音视频/击键窃密后门
* **活跃时间与地区**：2016 年 1 月（卡巴斯基首次发现该跨平台家族 Windows 与 Linux 变种）至 2016 年 9 月（卡巴斯基研究员 Stefan Ortloff 披露 OS X 变种 `Backdoor.OSX.Mokes.a`，分析记录涉及日期 2016-09-07） · 全球范围针对 OS X（兼跨 Windows、Linux 平台）
* **涉事软件与样本**：
  * **恶意家族**：`Backdoor.OSX.Mokes.a`（卡巴斯基启发式检出名 `HEUR:Backdoor.OSX.Mokes.a`；基于 C++ 与 Qt 跨平台框架编写并静态链接 OpenSSL，体积约 14 MB，Mach-O x86_64 架构；获取样本名为 `"unpacked"`，推测在野同其 Linux 变种一样经加壳分发）
  * **SHA-256 哈希**：`664e0a048f61a76145b55d1f1a5714606953d69edccec5228017eb546049dc8c`
  * **仿冒驻留路径（按可用顺序选取首个可用位置）**：
    * `$HOME/Library/App Store/storeuserd`
    * `$HOME/Library/com.apple.spotlight/SpotlightHelper`
    * `$HOME/Library/Dock/com.apple.dock.cache`
    * `$HOME/Library/Skype/SkypeHelper`
    * `$HOME/Library/Dropbox/DropboxCache`
    * `$HOME/Library/Google/Chrome/nacld`
    * `$HOME/Library/Firefox/Profiles/profiled`
  * **持久化 LaunchAgents**：`$HOME/Library/LaunchAgents/$filename.plist`（例如 `storeuserd.plist`）
  * **C2 服务器与伪装特征**：`158.69.241[.]141`、`jikenick12and67[.]com`、`cameforcameand33212[.]com`；硬编码 HTTP `User-Agent` 为 `Mozilla/5.0 (Macintosh; Intel Mac OS X 10_9_3) AppleWebKit/537.75.14 (KHTML, like Gecko) Version/7.0.3 Safari/7046A194A`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：诱导运行跨平台后门初始二进制

* **行为序列与强迫交互**：
  1. 受害者在 OS X 端被诱导运行初始约 14 MB 的 Mach-O x86_64 可执行体（卡巴斯基获取的样本文件名为 `"unpacked"`，推测在野投递时会如其 Linux 变种般进行加壳伪装）。
  2. 进程启动后无任何正常应用主界面，直接在后台进入自复制与驻留流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：仿冒苹果原生服务与主流软件名称隐藏驻留

* **行为序列与强迫交互**：
  1. 首次执行后，后门按硬编码优先级依次探测用户 `Library` 目录，将自身复制到首个可用位置并重命名为看似合法的苹果系统辅助进程或常用软件组件：依次为 `$HOME/Library/App Store/storeuserd`、`$HOME/Library/com.apple.spotlight/SpotlightHelper`、`$HOME/Library/Dock/com.apple.dock.cache`、`$HOME/Library/Skype/SkypeHelper`、`$HOME/Library/Dropbox/DropboxCache`、`$HOME/Library/Google/Chrome/nacld`、`$HOME/Library/Firefox/Profiles/profiled`。
  2. 随即在 `$HOME/Library/LaunchAgents/` 下创建对应的 `.plist` 文件（如 `storeuserd.plist`），配置 `RunAtLoad` 与 `KeepAlive` 为 `true`，实现开机自启与进程保活，使活动监视器与系统启动项检查中仅显示伪装后的良性组件名。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（主要依赖目录名与服务标识 `storeuserd`、`SpotlightHelper`、`com.apple.dock.cache`、`SkypeHelper`、`DropboxCache`、`nacld`、`profiled` 实施视觉混淆）。

![阶段 2 实景（报告原图）：受感染主机中生成的 /Users/.../Library/LaunchAgents/storeuserd.plist 配置，将后门伪装为 App Store 的 storeuserd 并开启 RunAtLoad 与 KeepAlive 保活](../../../../assets/report_screenshots/p1_perm/securelist-com-193118e870_67e47e08.png)

#### 阶段 3：伪装 Safari 流量发送 HTTP 心跳并升级 AES-256-CBC 通道

* **行为序列与强迫交互**：
  1. 驻留完成后，后门首先通过 TCP 80 端口向 C2 服务器发起 HTTP 心跳连接，请求头中硬编码伪装为旧版 Safari 浏览器的 `User-Agent` 字符串。
  2. C2 服务端对该心跳请求返回一个长度为 208 字节的 `text/html` 响应；确认上线后，后门随即通过 TCP 443 端口使用 AES-256-CBC 算法（静态链接 OpenSSL 实现 `_AES_set_encrypt_key`）建立强加密控制通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：每 30 秒自动截屏、录制音视频、击键监控与文档窃密

* **行为序列与强迫交互**：
  1. 通道建立后，后门在后台初始化多项窃密模块：调用 `AbScreenCapture` 每 30 秒自动截取一次屏幕画面；调用 `AudioCaptureSession` 进行音频录制（并支持音视频捕获）；调用 `EKomsUserActivity` 监听用户活动与全局击键；调用 `AbRemovableStorageMonitorService` 监控可移动存储设备接入。
  2. 同步扫描文件系统搜寻 Office 文档（`xls`、`xlsx`、`doc`、`docx`），并支持 C2 下发自定义文件过滤器扩大监控范围以及在受控主机执行任意系统命令。
  3. 当 C2 服务器暂不可达时，后门依据 Qt `QDir::tempPath()` 规则将采集数据以特定命名格式暂存于 `$TMPDIR`（若未定义则存于 `/tmp/`），待网络恢复后加密外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **持久化 LaunchAgent 配置示例（`storeuserd.plist`）**：
  ```xml
  <?xml version="1.0" encoding="UTF-8"?>
  <!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
  <plist version="1.0">
  <dict>
      <key>Label</key>
      <string>storeuserd</string>
      <key>ProgramArguments</key>
      <array>
          <string>/Users/<redacted>/Library/App Store/storeuserd</string>
      </array>
      <key>RunAtLoad</key>
      <true/>
      <key>KeepAlive</key>
      <true/>
  </dict>
  </plist>
  ```
* **逆向模块与类符号特征（IDA 剖析）**：
  * 加密初始化：`_AES_set_encrypt_key`（静态链接 OpenSSL，TCP 443 AES-256-CBC 通信）
  * 用户活动与击键监控：`EKomsUserActivity` 相关方法
  * 音频采集：`AudioCaptureSession` 相关方法
  * 移动存储监控：`AbRemovableStorageMonitorService` 相关方法
  * 高频屏幕捕获：`AbScreenCapture` 启动逻辑（每 30 秒周期触发）
  * 文档过滤器：内置 `xls`、`xlsx`、`doc`、`docx` 文件过滤特征
* **离线暂存临时文件命名规则**：
  * 截屏文件：`$TMPDIR/ss0-DDMMyy-HHmmss-nnn.sst`
  * 音频文件：`$TMPDIR/aa0-DDMMyy-HHmmss-nnn.aat`
  * 键盘记录：`$TMPDIR/kk0-DDMMyy-HHmmss-nnn.kkt`
  * 任意采集数据：`$TMPDIR/dd0-DDMMyy-HHmmss-nnn.ddt`
  * 注：`DDMMyy` 为日期（如 `070916` 代表 `2016-09-07`），`HHmmss` 为时间（如 `154411` 代表 `15:44:11`），`nnn` 为毫秒；若环境变量 `$TMPDIR` 未定义则默认落盘于 `/tmp/`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Missing Piece – Sophisticated OS X Backdoor Discovered](https://securelist.com/the-missing-piece-sophisticated-os-x-backdoor-discovered/75990)
