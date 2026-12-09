# [事件] MacSpy暗网间谍即服务生成无Dock图标伪装应用诱导运行窃取钥匙串剪贴板与屏幕录音案

* **攻击类型**：暗网间谍软件即服务（MaaS）与未签名后门放行诱导（投递无签名后台间谍载荷并依托系统启动代理与 Tor 通道持续窃取键盘、屏幕、音频及剪贴板数据）
* **活跃时间与地区**：2017 年 6 月由安全研究员 Catalin Cimpanu 发现并由 Objective-See 等机构完成技术剖析 · 全球范围（通过暗网站点面向不特定购买方分发） · 早期针对 macOS 平台的暗网间谍软件即服务（MaaS）代表，提供免费基础版与付费扩展版两类分级载荷（原文未披露实际感染设备数或定价详情）
* **涉事软件与样本**：暗网 MaaS 平台 `MacSpy`（被研究者指出与 MacRansom 可能出自同一作者） · 样本签名状态：无代码签名（unsigned Mach-O） · 持久化与伪装路径：`~/Library/LaunchAgents/com.apple.webkit.plist`、`~/Library/.DS_Stores/updated` · 内嵌代理组件：`webkitproxy`、`libevent-2.0.5.dylib`（监听本地 SOCKS5 `127.0.0.1:47905`） · 暂存与 C2：`~/Library/.DS_Stores/data/tmp/SystemInfo`、Tor `.onion` 上传端（原文脱敏为 `http://<redacted>.onion/upload`） · 原文未披露具体样本 SHA-256/MD5 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（暗网 MaaS 门户宣传与载荷分发）

* **行为序列与强迫交互**：
  1. 威胁行为者在暗网架设 `MacSpy` 间谍软件即服务门户，将平台宣传为“最精密的 Mac 间谍软件”，面向买家提供预编译木马，并区分免费基础版与额外支持完整外传、勒索能力及社交媒体数据访问的付费高级版。
  2. 平台本身不绑定单一传播漏洞，而由购买方负责投递；据 AlienVault 分析记录，作者在说明文档中建议操作者将预编译程序手动复制至目标 Mac 并触发执行。
* **真实诱骗原话 / 界面文案**：

> **【暗网门户宣传原话】**
> * `"most sophisticated Mac spyware"`（“最精密的 Mac 间谍软件”）
>
> **【原文转述话术】**
> * 暗网页面宣传该间谍程序支持键盘击键记录、桌面截屏、音频录制与剪贴板采集等功能（付费版宣称附加完整文件外传、勒索与社交平台数据访问能力），并建议购买方将预编译文件直接复制至目标 Mac 运行。

#### 阶段 2：诱导运行与绕过 Gatekeeper 未签名阻断

* **行为序列与强迫交互**：
  1. 受害者（或具有本地接触条件的投递者）在目标 macOS 主机上尝试运行投递的 `MacSpy` 预编译二进制程序。
  2. 由于该可执行文件未具备有效 Apple 开发者签名，Gatekeeper 默认阻止其直接启动，需由用户或本地操作者显式确认允许执行未签名代码方能进入运行阶段。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：反分析检测与系统伪装路径持久化

* **行为序列与强迫交互**：
  1. 程序启动后首先执行多项反调试与反虚拟机校验，若检测到调试器附加或虚拟化硬件特征则停止后续恶意逻辑。
  2. 通过检测后，样本动态生成并写入 `~/Library/LaunchAgents/com.apple.webkit.plist`，将复制至隐藏目录的本体 `~/Library/.DS_Stores/updated` 配置为随用户登录自动启动且保活运行的守护进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐私数据持续采集与 Tor 隐蔽回传

* **行为序列与强迫交互**：
  1. 驻留后门持续采集受感染终端的键盘输入、屏幕截图、麦克风音频、剪贴板内容及主机环境信息，并将采集结果暂存于 `~/Library/.DS_Stores/data/tmp/` 目录下（如 `SystemInfo`）。
  2. 载荷随包携带并启动重命名为 `webkitproxy` 的 Tor 代理及依赖库 `libevent-2.0.5.dylib`，经由本地 SOCKS5 通道将临时采集文件以 HTTP POST 方式定期上传至 `.onion` C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **动态 LaunchAgent 构建与伪装驻留**：逆向分析函数 `sub_10008c510` 显示载荷在运行期动态构造属性列表并落盘为 `~/Library/LaunchAgents/com.apple.webkit.plist`，借助 `com.apple.webkit` 标签名与 `.DS_Stores` 隐藏目录掩盖恶意属性，同时设置 `RunAtLoad` 与 `KeepAlive` 为真以确保重启后自动恢复驻留。
* **反调试与虚拟机环境规避**：AlienVault 与 Objective-See 分析证实样本综合运用进程调试拒绝机制（`ptrace` 配合 `PT_DENY_ATTACH`）、`sysctl`（`KERN_PROC` / `KERN_PROC_PID`）检测 `P_TRACED` 标志位、多核 CPU 与至少 4 GB 内存校验，以及读取 `sysctl hw.model` 核验型号字符串是否包含 `"Mac"`（以此剔除 `VMware7,1` 等常见分析沙箱）。
* **内置 Tor 代理外传架构**：样本打包了合法 Tor 二进制及其动态库（伪装命名为 `webkitproxy` 与 `libevent-2.0.5.dylib`），在本地建立 `127.0.0.1:47905` SOCKS5 代理，将 `~/Library/.DS_Stores/data/tmp/SystemInfo` 等暂存文件以未加密 HTTP 表单回传至 `.onion` 服务端。
* **端侧防御与清除要点**：维持 Gatekeeper 对未签名程序的默认阻断策略可从源头拦截首次运行；清除感染需通过 `launchctl` 卸载 `com.apple.webkit.plist`，并删除对应 PLIST 配置及 `.DS_Stores` 下的持久化后门组件。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mac Malware of 2017: MacSpy Spyware-as-a-Service Technical Analysis](https://objective-see.org/blog/blog_0x25.html)
