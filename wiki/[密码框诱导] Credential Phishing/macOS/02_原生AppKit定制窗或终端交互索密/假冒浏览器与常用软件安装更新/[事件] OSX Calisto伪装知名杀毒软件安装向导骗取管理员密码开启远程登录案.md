# [事件] OSX Calisto伪装知名杀毒软件安装向导骗取管理员密码开启远程登录案

* **攻击类型**：macOS 伪装安全软件安装包社会工程诱骗 + 高权限后门驻留与钥匙串窃密（`OSX.Calisto` / `Backdoor.OSX.Proton` 早期原型）
* **活跃时间与地区**：样本最早于 2016 年 8 月 2 日上传至 VirusTotal，潜伏至 2018 年 5 月才出现首批引擎检出，2018 年 7 月由 Kaspersky Securelist 披露 · 全球 · 原文未披露具体感染规模（推测为早期原型或受限分发）
* **涉事软件与样本**：
  * **伪装载体**：高仿 `Intego Mac Internet Security X9`（第九代）的未签名安装磁盘映像 `Intego_v9.0.3_websetup.dmg`（4.9 MB，SHA-256: `0ec3b65534ef09f83b3f43d93b015a7a2cc2534c5f7f251400c5227fd1cabad9`，SHA-1: `55800dc173d80a8a4ab7685b0a4f212900778fa0`，MD5: `d7ac1b8113c94567be4a26d214964119`）
  * **恶意 Mach-O 主程序**：MD5 `2f38b201f6b368d587323a1bec516e5d`（静态字符串包含 `com.proton.calisto.plist`）
  * **驻留路径与隐私目标**：`/System/Library/`、`/Library/LaunchAgents/`、`/Library/Application Support/com.apple.TCC/TCC.db`、数据暂存隐藏目录 `~/.calisto`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿知名杀毒软件未签名镜像投递

* **行为序列与强迫交互**：
  1. 攻击者构建未签名的安装镜像 `Intego_v9.0.3_websetup.dmg`，在外观样式、版本编号（第九代）与界面引导上高度模仿 Intego 官方安全软件 `Mac Internet Security X9`，令未接触过原版的用户极难辨别真伪。
  2. 该样本自 2016 年 8 月上传至 VirusTotal 后长达近两年未被安全软件检出，直至 2018 年 5 月才录得 `2/59` 的检出记录。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：VirusTotal 检索显示的伪装镜像 Intego_v9.0.3_websetup.dmg 哈希、体积与首次提交记录（2016-08-02）](../../../../assets/report_screenshots/p1_perm/securelist-com-08a11aa0c4_553a27ae.png)

#### 阶段 2：虚假许可协议与管理员登录凭据骗取

* **行为序列与强迫交互**：
  1. 安装程序启动后先展示高仿安全软件许可协议页面（文本与 Intego 官方新版略有差异，疑取自产品早期版本）。
  2. 随后模拟 macOS 安装安全软件需修改系统设置的常见交互，向受害者弹出登录名与管理员密码输入框，诱使受害者主动输入系统高权限凭据。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 伪装“杀毒软件”向导在呈现许可协议后，以在 macOS 上安装能够修改系统配置的程序为由，请求用户输入系统的登录账号与密码（原文未引述该窗口逐字文本）。

#### 阶段 3：虚假报错障眼法与 SIP 依赖型持久化落地

* **行为序列与强迫交互**：
  1. 获取用户输入凭据后，安装器故意短暂挂起，随后弹出虚假安装报错提示，引导受害者自行前往杀毒软件开发者官方网站重新下载安装正版，以此掩护后台窃密与驻留行为并降低受害者警觉。
  2. 后台首先在 `~/.calisto` 隐藏目录下汇总系统钥匙串数据、弹窗捕获的登录凭据、网络配置信息以及 Google Chrome 数据（历史记录、书签与 Cookies）。
  3. 若受害设备已启用系统完整性保护（SIP），木马在尝试修改受保护系统路径时发生报错并终止执行；若系统处于未启用 SIP 状态，木马则将自身复制至 `/System/Library/`，在 `/Library/LaunchAgents/` 写入启动代理，卸载清除原始 DMG，并试图直接篡改 `TCC.db` 以免交互方式将自身写入“辅助功能（Accessibility）”授权名单。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 窃密向导在取得凭据并短暂卡顿后弹出异常提示，宣称安装过程发生错误，并建议用户从杀毒软件开发商官方网站重新下载新的安装包。

#### 阶段 4：开启远程登录、激活隐藏 root 账户与数据回传

* **行为序列与强迫交互**：
  1. 在 SIP 未启用的设备上，木马继续利用所获高权限开启系统远程登录（Remote Login）与屏幕共享（Screen Sharing），并将远程访问权限向所有用户放开。
  2. 同时激活 macOS 默认禁用的隐藏 `root` 账户并写入硬编码密码（报告指出该样本在系统重启后仍会再次弹窗等待该新建 `root` 口令输入，体现其原型阶段的粗糙逻辑）。
  3. 最后木马尝试将 `~/.calisto` 中打包的数据回传至攻击者 C2 服务器（Kaspersky 分析时该 C2 已失效无响应）；静态分析亦发现内部残留 USB 内核扩展加载、用户目录窃密与系统自毁等未完工代码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Proton 家族早期原型溯源**：二进制内置 `com.proton.calisto.plist` 字符串，其伪装知名安全软件分发、盗取系统钥匙串（依赖用户登录口令解密）及浏览器敏感数据的设计思路，与 2017 年集中出现的 `Backdoor.OSX.Proton`（曾伪装赛门铁克杀毒产品）高度一致。结合其多处未完工且在后续 Proton 中剔除的冗余模块，Kaspersky 判断 Calisto 极可能为 Proton 家族的最早原型或测试版本。
* **SIP 与 TCC 防护边界**：样本约成稿于 2016 年或更早，未适配 OS X El Capitan 引入的 SIP 机制。其复制文件进 `/System/Library/` 以及直接写库篡改 `/Library/Application Support/com.apple.TCC/TCC.db` 获取辅助功能权限的逻辑，在开启 SIP 的系统上均会因受保护目录写拒绝而失败中止。
* **防御与检测要点**：保持 macOS 系统更新并严禁关闭 SIP；仅从官网或 App Store 运行具备合法开发者签名的安全软件包；重点审计非官方签名程序写入 `~/.calisto` 隐藏目录、`LaunchAgents` 异常驻留、篡改 `TCC.db` 以及批量开启 Remote Login / Screen Sharing 与启用 `root` 账户的行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Calisto Trojan for macOS: the first member of the Proton malware family? - Kaspersky Securelist](https://securelist.com/calisto-trojan-for-macos/86543)
