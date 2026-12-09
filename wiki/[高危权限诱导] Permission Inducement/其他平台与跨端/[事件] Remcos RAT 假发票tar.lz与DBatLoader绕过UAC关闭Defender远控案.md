# [事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案

* **攻击类型**：高危权限诱导 / 权限提升与防御规避（Privilege Escalation / Defense Evasion）及远控窃密
* **活跃时间与地区**：2016–2023（Remcos 自 2016 年流传；Trend Micro 于 2019 年 7–8 月披露 `.ace` 新订单 AutoIt 变体；SentinelOne 于 2023 年 3 月披露 DBatLoader 东欧企业浪潮，公有云载荷链接最长存活超 1 个月） · 东欧及全球企业销售与财务部门
* **涉事软件与样本**：合法商业远控软件被恶意滥用为 `Remcos RAT`（含 Professional v1.7 等版本）；加载器 `DBatLoader`（滥用 `drive.google.com`、`onedrive.live.com` 托管二阶段载荷）及 AutoIt 封装器 `Boom.exe`；伪装载体包括 `tar.lz` 发票/招标压缩包（内含双扩展名与 Office/LibreOffice/PDF 伪装图标）与 `.ace` 订单压缩包 `Purchase order201900512.ace`（发件邮箱 `rud-division@alkuhaimi[.]com`）；主要样本 SHA-256：`cf624ccc3313f2cb5a55d3a3d7358b4bd59aa8de7c447cdb47b70e954ffa069b`（`.ace` 附件）、`1108ee1ba08b1d0f4031cda7e5f8ddffdc8883db758ca978a1806dae9aceffd1`（`Boom.exe`）、`6cf0a7a74395ee41f35eab1cb9bb6a31f66af237dbe063e97537d949abdc2ae9`（`remcos.ex$`）；C2 普遍依托 DuckDNS 动态域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假发票与采购订单邮件精准投递

* **行为序列与强迫交互**：
  1. **案例 A（SentinelOne 2023，东欧企业浪潮）**：攻击者瞄准东欧机构与企业的销售部门及公开对外联系邮箱，借助被攻陷私人邮箱或与目标同国别顶级域的公共邮箱（如 `.ua`），冒充存在合理业务往来的本地机构发送财务发票或招标文件钓鱼邮件，附带 `tar.lz` 压缩包（如 `FAKTURA...tar.lz`）；邮件常无正文、采用目标本国语言或使用简短英文催促查收。
  2. **案例 B（Trend Micro 2019，新订单诱饵）**：攻击者使用合法域名邮箱 `rud-division@alkuhaimi[.]com` 投递伪装为新采购订单通知的钓鱼邮件，携带罕见 `.ace` 压缩格式附件 `Purchase order201900512.ace` 以规避传统邮件网关过滤。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题与正文（SentinelOne 2023 实证邮件）】**
> * 邮件主题：`"INVOICE"`（发票）
> * 邮件正文：`"Good morning! We have sent the Invoice order we made. Attached here is the Invoice receipt. Please acknowledge. Thank you!"`（早上好！我们已发送所下发票订单。附件为发票收据，请查收确认。谢谢！）
>
> **【钓鱼邮件主题（Trend Micro 2019 实证邮件）】**
> * 邮件主题：`"RE: NEW ORDER 573923"`（回复：新订单 573923）

![阶段 1 实景（报告原图）：DBatLoader/Remcos 东欧企业钓鱼邮件实样，以英文发票收据话术诱导查收 FAKTURA 命名 tar.lz 压缩附件（SentinelOne）](../../assets/report_screenshots/p1_perm/www-sentinelone-com-da05f87d73_8f2f3b7d.png)

#### 阶段 2：伪装文档图标解压运行与载荷释放

* **行为序列与强迫交互**：
  1. 压缩包内的 `DBatLoader` 可执行文件通过双扩展名与伪造 Microsoft Office、LibreOffice 或 PDF 文档图标伪装成常规办公文件，诱骗员工解压后直接双击运行。
  2. 在 `DBatLoader` 链路中，首阶段启动后立即访问托管于 Microsoft OneDrive 或 Google Drive 的个人存储链接拉取高度混淆的二阶段载荷，借正常公有云流量掩盖恶意下载行为。
  3. 在 AutoIt 链路中，压缩包释放的 `Boom.exe` 将自身复制至用户漫游目录（`%AppData%` 下伪装系统组件名），经多层字符串解码与壳代码加载后从自身资源节还原出核心 `Remcos RAT` 可执行文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：静默绕过 UAC 提权、关闭防护与持久化

* **行为序列与强迫交互**：
  1. **伪受信任目录绕过 UAC 与 Defender 豁免（DBatLoader 链路）**：加载器在 `%Public%\Libraries` 释放辅助脚本与劫持组件，通过构造带尾随空格的仿冒受信任系统目录并配合自动提权系统程序 `easinvoker.exe` 的 DLL 搜索顺序劫持（`netutils.dll`），在不弹出 UAC 确认框的情况下获取高权限执行上下文；随后在后台隐藏窗口中将整个 `C:\Users` 目录加入 Microsoft Defender 扫描排除清单，消除后续载荷落盘与运行告警。
  2. **系统组件 UAC 绕过（AutoIt 链路）**：加载器依据目标 Windows 版本自适应滥用 `eventvwr` 或 `fodhelper` 机制绕过 UAC 提权限制。
  3. **跨重启驻留**：`DBatLoader` 将自身复制至 `%Public%\Libraries` 并经由当前用户启动注册表键指向 Internet 快捷方式维持重启自启；AutoIt/Remcos 变体则将本体部署至 `%AppData%` 并写入开机自启注册表项，完成后自删除初始脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：进程注入远控上线与敏感资产收割

* **行为序列与强迫交互**：
  1. 加载器通过进程注入激活 `Remcos RAT` 主载荷，从自身加密资源区（`SETTING`）解密运行配置与通信密钥，并创建互斥体防重复感染。
  2. `Remcos` 采集受害主机名、用户名与系统版本等指纹信息，以 RC4 加密封装后回连 DuckDNS 等动态域名 C2 服务器。
  3. 攻击者通过远控通道全面接管终端，重点执行键盘记录、屏幕截屏、浏览器 Cookie 与凭据窃取、剪贴板读写以及远程命令与文件/注册表操控，支撑后续商业间谍或金融欺诈活动。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DBatLoader 云端分阶段与无弹窗提权架构（SentinelOne 逆向）**：将加密二阶段载荷托管于合法公有云存储以绕过网络信誉拦截；利用 Windows 底层文件系统对尾随空格路径的解析差异构造仿冒受信任目录，配合自动提权程序 DLL 劫持绕过 UAC 并静默篡改 Defender 排除策略，执行完毕后立即清理仿冒目录以擦除痕迹。
* **AutoIt 封装器多层混淆与反分析机制（Trend Micro 逆向）**：`Boom.exe` 在编译后的 AutoIt 脚本中嵌入大量垃圾代码、动态字符编码拼接及自定义资源翻转替换逻辑，集成虚拟机进程检查（`vmtoolsd.exe`、`vbox.exe`）与调试器检测（检测到调试环境时弹出 `"This is a third-party compiled AutoIt script."` 提示并退出）。
* **防御与检测要点**：终端侧应启用始终通知级别的 UAC 策略，重点监控异常公有云原始载荷拉取、`%Public%\Libraries` 可疑文件落地、含尾随空格的系统目录创建及非运维进程修改防病毒扫描排除项等高危行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [DBatLoader and Remcos RAT Sweep Eastern Europe - SentinelOne](https://www.sentinelone.com/blog/dbatloader-and-remcos-rat-sweep-eastern-europe)
  * [Analysis: New Remcos RAT Arrives Via Phishing Email - Trend Micro](https://www.trendmicro.com/en/research/19/h/analysis-new-remcos-rat-arrives-via-phishing-email.html)
