# [事件] OSX.Bella借签名应用Dokument伪装文档弹出文件已损坏假告警掩护后台钓鱼管理员密码导出钥匙串案

* **攻击类型**：高危权限诱导 · 签名合法性滥用与伪装文档诱导运行 + 假系统报错掩护 + 提权密码钓鱼与全量隐私窃密木马（OSX.Bella / OSX.Dok.B Dropper）
* **活跃时间与地区**：2017 年 4 月下旬至 5 月 2 日披露 · 欧洲与全球范围（C2 服务器位于俄罗斯莫斯科托管商处）· 与 OSX.Dok 投放器使用同一被吊销的开发者签名证书并于相近时间首次上传至 VirusTotal
* **涉事软件与样本**：
  * **伪装载体**：压缩应用包 `Dokument.app`（伪装为普通文档，携带与 OSX.Dok 同源的 Apple 开发者签名证书，后被吊销；释放驻留路径 `/Users/Shared/AppStore.app`）
  * **恶意家族**：投放器 `OSX.Dok.B` / 开源 Python 远控后门 `Bella`（GitHub 作者标识为 `Noah`，2017 年 2 月发布；Malwarebytes 检测名为 `OSX.Bella`）
  * **C2 服务器**：`185.68.93.74:4545`（IP 归属俄罗斯莫斯科某主机托管公司）
  * **持久化与驻留路径**：`/Users/Shared/AppStore.app`、`~/Library/Containers/.bella/Bella`、`~/Library/Containers/.bella/bella.db`、`~/Library/LaunchAgents/com.apple.iTunes.plist`（若取得 `root` 权限，则转而部署至根级 `/Library` 对应目录）
  * **样本哈希（SHA-256）**：`54ee71f6ad1f91a6f162bd5712d1a2e3d3111c352a0f52db630dcb4638101938`（`OSX.Dok.B` Dropper）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：带签名伪装文档应用投递与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 攻击者通过邮件等渠道投递压缩应用包 `Dokument.app`，将可执行程序伪装成待查阅的普通文档，并利用受害者对常见德语/欧洲语系文档名称（`Dokument`）的习惯性信任诱导下载解压。
  2. 该投放器使用与此前大规模拦截 HTTP/HTTPS 流量的 `OSX.Dok` 木马相同的有效 Apple 开发者证书进行代码签名，从而在初始阶段直接绕过 macOS Gatekeeper 的未签名拦截机制（该签名证书随后被苹果吊销）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段外层邮件诱骗的具体正文话术。

#### 阶段 2：双击触发“应用已损坏”假报错掩护并自毁外层载体

* **行为序列与强迫交互**：
  1. 受害者双击运行 `Dokument.app` 后，投放器先将自身复制到系统共享目录 `/Users/Shared/AppStore.app`。
  2. 紧接着，程序在前台弹出一个与 `OSX.Dok` 同款的虚假错误提示框，声称当前应用程序已损坏（damaged），以此解释为何“文档”无法正常打开并麻痹受害者。
  3. 与 `OSX.Dok` 全屏弹出伪造 `"OS X Updates Available"`（OS X 可用更新）窗口的强迫交互不同，`OSX.Bella` 变种在弹出“已损坏”告警框约一分钟后即自动关闭窗口并删除外层投放器自身，制造“文件损坏打不开”的假象以消除用户疑虑。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（虚假应用损坏告警弹窗）】**
> * 原文转述投放器在前台弹出一个声称该应用程序已损坏的警告框（"displays the same alert claiming that the app is damaged"），随后约一分钟自动关闭并自我删除；该变种未展示 OSX.Dok 所用的全屏假冒 `"OS X Updates Available"`（OS X 可用更新）窗口。

#### 阶段 3：后台静默部署 Bella 后门并借密码钓鱼弹窗或漏洞提权

* **行为序列与强迫交互**：
  1. 在前台假报错掩护的同时，投放器在后台下载并安装由 GitHub 用户 `Noah` 于 2017 年 2 月开源发布的 Python 全功能远控后门 `Bella`，将其脚本、数据库与启动代理写入 `~/Library/Containers/.bella/Bella`、`~/Library/Containers/.bella/bella.db` 与 `~/Library/LaunchAgents/com.apple.iTunes.plist`（伪装为 Apple iTunes 启动代理）。
  2. 为解锁需高权限才能执行的数据窃取与系统级控制能力，`Bella` 内置两种提权路径：在 macOS 10.12.1 及更早版本上尝试利用系统漏洞直接提权至 `root`；在不受漏洞影响的系统上，则向用户弹出钓鱼窗口骗取管理员账户密码。
  3. 一旦取得 `root` 权限，恶意程序不再仅局限于当前用户目录，而是将对应组件与持久化配置迁移安装至系统根级 `/Library` 目录中，确保跨会话与重启后的持久控制。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（管理员密码钓鱼与伪装持久化）】**
> * 报告指出 `Bella` 具备通过弹窗钓鱼获取管理员用户密码的提权能力（"phishing to obtain an admin user password"），并将持久化启动代理命名为 `com.apple.iTunes.plist` 以冒充苹果官方组件。

#### 阶段 4：全量钥匙串导出、聊天记录窃取与音视频实时监控

* **行为序列与强迫交互**：
  1. 驻留成功后，`Bella` 主动连接配置在脚本中的俄罗斯莫斯科 C2 服务器 `185.68.93.74`（端口 `4545`）等待远控指令。
  2. 结合 `Noah` 此前开发的 iCloud 授权令牌窃取及 Chrome 密码/信用卡窃取脚本能力，`Bella` 面向终端与企业用户实施全维度隐私与凭据收割：
     - 导出系统钥匙串（Keychain），包括企业代码签名证书、各类系统与服务密码；
     - 窃取 iMessage 与 SMS 短信聊天记录；
     - 通过 Find My iPhone 与 Find My Friends 追踪并获取设备地理位置；
     - 调用麦克风与摄像头采集音频及画面，截取并回传桌面屏幕截图；
     - 开启远程 Shell 与远程屏幕共享控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **投放器与后门分离及外层自毁机制**：
  * 投放器样本 `OSX.Dok.B`（SHA-256：`54ee71f6ad1f91a6f162bd5712d1a2e3d3111c352a0f52db630dcb4638101938`）外层伪装为 `Dokument.app` 并复用被吊销前有效的开发者签名绕过 Gatekeeper。
  * 启动后复制本体至 `/Users/Shared/AppStore.app`，以“应用已损坏”弹窗拖延约 1 分钟掩护后台落盘，随后删除外层投放器以降低终端排查可见性。
* **Bella Python 后门配置与持久化路径**：
  * 开源后门脚本可通过配置项定制 C2 通信参数，本案捕获样本硬编码如下回连配置：

```python
host = '185.68.93.74' #Command and Control IP (listener will run on)
port = 4545 #What port Bella will operate over
```

  * 默认用户级安装与数据库、LaunchAgent 落盘路径（取得 `root` 后迁移至根 `/Library` 对应路径）：

```text
~/Library/Containers/.bella/Bella
~/Library/Containers/.bella/bella.db
~/Library/LaunchAgents/com.apple.iTunes.plist
```

* **提权与权限依赖特征**：
  * `Bella` 整合了针对 macOS 10.12.1 及以下版本的本地提权漏洞利用模块与面向高版本系统的管理员密码钓鱼模块；部分敏感能力依赖 `root` 权限触发，但基础监听与部分用户态数据窃取无需 `root` 即可运行。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [OSX.Bella: Signed Dokument.app Dropper Deploys Bella RAT to Phish Passwords and Keychain](https://www.darkreading.com/application-security/osx-bella-mac-malware-strikes-again)
