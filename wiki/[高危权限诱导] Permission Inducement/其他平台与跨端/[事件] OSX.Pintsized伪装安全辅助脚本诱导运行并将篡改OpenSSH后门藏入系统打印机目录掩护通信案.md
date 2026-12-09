# [事件] OSX.Pintsized伪装安全辅助脚本诱导运行并将篡改OpenSSH后门藏入系统打印机目录掩护通信案

* **攻击类型**：高危权限诱导 · 系统守护进程名称/目录仿冒（`cupsd` 打印服务伪装）+ 篡改无日志 OpenSSH 反向加密后门
* **活跃时间与地区**：2013 年 2 月（Intego 于 2013-02-18 首次公开披露，2013-02-19 更新补充技术细节） · 全球范围针对 OS X 系统的定向攻击（Targeted Attack；披露时相关网络基础设施已被安全社区 sinkhole 黑洞化接管，Apple XProtect 当时尚未覆盖检测）
* **涉事软件与样本**：
  * **恶意家族**：`OSX/Pintsized.A`
  * **组件与伪装文件名**：
    * 一阶段明文 Perl 脚本（建立反向控制通道）
    * 二阶段二进制：`cupsd`（Mach-O 二进制，实为经篡改编译的 OpenSSH 6.0p1，隐藏于系统打印服务相关目录）
    * 关联配置文件：`com.apple.cocoa.plist`、`com.apple.cupsd.plist`、`com.apple.cups.plist`、`com.apple.env.plist`
  * **加密与 C2 基础设施**：内嵌 RSA 私钥（`RSAprivkey`）加密 C2 通信；已知被 sinkhole 的 C2 域名包括 `corp-aapl.com`（仿冒苹果公司股票代码 `AAPL` 拼写）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向投放并绕过 Gatekeeper 落地

* **行为序列与强迫交互**：
  1. 攻击者针对特定目标主机发起定向攻击，Intego 分析认为其初始阶段很可能利用漏洞绕过 macOS Gatekeeper 防护使载荷成功落地执行。
  2. 因为目标属于定向选定、攻击者已预先掌握受害主机网络位置，后续通信架构无需由受害端主动外联广播寻找控制端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：明文 Perl 脚本建立反向 Shell 规避防火墙

* **行为序列与强迫交互**：
  1. 第一阶段由明文 Perl 脚本组件运行，在受害 OS X 主机上设置反向 Shell 机制。
  2. 不同于常规木马主动向外部服务器上报上线，该机制改为由外部控制端定期主动联系受感染主机下发指令，借此规避防火墙对异常出站回连的拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：释放篡改版 OpenSSH 伪装为 `cupsd` 打印机守护进程并驻留

* **行为序列与强迫交互**：
  1. 由于明文 Perl 脚本在人工排查时较易暴露，第二阶段核心后门释放了一个基于 OpenSSH 6.0p1 深度修改编译的 Mach-O 二进制文件，并将其重命名为 macOS 原生打印守护进程同名标识 `cupsd`。
  2. 该恶意 `cupsd` 被放置在通常用于系统打印服务的目录中，并配合生成 `com.apple.cocoa.plist`、`com.apple.cupsd.plist`、`com.apple.cups.plist`、`com.apple.env.plist` 等多个仿冒苹果官方命名规范的 `.plist` 文件实现隐蔽驻留。
  3. 当管理员或用户查看进程列表与外联状态时，界面上仅显示 `cupsd` 在对外连接，极易误判为本机正在通过网络打印机执行正常打印任务，从而放弃进一步追查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（主要利用系统组件名 `cupsd`、打印目录路径及 `com.apple.*` plist 命名对系统管理员实施视觉认知误导）。

#### 阶段 4：禁用历史记录的 RSA 加密 C2 远控通信

* **行为序列与强迫交互**：
  1. 经篡改的 OpenSSH 6.0p1 后门移除了命令历史日志保存功能，攻击者执行远控命令后不会在系统留存本地历史记录。
  2. 后门使用内嵌 RSA 密钥加密控制信道流量，与诸如 `corp-aapl.com`（借用苹果股票代码 `AAPL` 构造的混淆域名）等 C2 基础设施通信，以实现长期隐蔽持久化控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（C2 域名 `corp-aapl.com` 借用 `AAPL` 股票代码拼写进行域名层面伪装）。

---

### 真实样本静态逆向与代码对抗特征

* **双阶段脚本 + 改造开源工具组合**：
  * **一阶段**：明文 Perl 脚本，负责构建反向控制接入以绕过出站策略限制。
  * **二阶段**：基于 `OpenSSH 6.0p1` 源码修改编译的 `cupsd`（Mach-O 二进制），彻底禁用命令历史日志写入，并内嵌 `RSAprivkey` 密钥对加密 C2 通信流。
* **系统命名空间混杂列表**：
  * `cupsd`（Mach-O 二进制，伪装 CUPS 打印守护进程）
  * `com.apple.cocoa.plist`
  * `com.apple.cupsd.plist`
  * `com.apple.cups.plist`
  * `com.apple.env.plist`
* **已知网络指标（IoC）**：
  * `corp-aapl.com`（报告发布时所有已知网络节点均已被 sinkhole）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Pint-Sized Backdoor for OS X Discovered Hiding as Printer Daemon](https://www.intego.com/mac-security-blog/pint-sized-backdoor-for-os-x-discovered)
