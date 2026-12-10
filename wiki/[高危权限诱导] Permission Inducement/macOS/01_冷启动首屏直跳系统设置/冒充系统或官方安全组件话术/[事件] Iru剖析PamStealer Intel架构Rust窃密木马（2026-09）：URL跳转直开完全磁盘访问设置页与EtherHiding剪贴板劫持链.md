# [事件] Iru剖析PamStealer Intel架构Rust窃密木马（2026-09）：URL跳转直开完全磁盘访问设置页与EtherHiding剪贴板劫持链

* **攻击类型**：macOS 窃密木马与高危权限诱导（诱导开启完全磁盘访问 + 伪造系统认证密码框 + 剪贴板加密地址劫持）
* **活跃时间与地区**：2026年8月下旬由自动化遥测捕获在野样本，2026年9月 Iru 披露分析（早期 `arm64` 变体于 2026年7月由 Jamf Threat Labs 首次披露）；面向全球 macOS 设备，内置俄罗斯及独联体（CIS）时区与语言地理围栏；原文未披露具体感染数量或涉案金额。
* **涉事软件与样本**：
  * **恶意家族与伪装形态**：`PamStealer`（Rust 编写；早期 `arm64` 版本曾伪装为剪贴板工具 `Maccy` 的木马化磁盘映像）；本次样本为多架构胖二进制（SHA-256 前缀 `a4537baf`，2,010,608 字节）中的 Intel `x86_64` 切片（`Mach-O thin, x86_64`，1,013,216 字节，归档包 318,272 字节）。
  * **样本哈希与签名**：主样本 SHA-256 `9ac76794c37798420a052fbe21066f8e790ba4574f540543bb6e924a1e3d47d7`；内嵌登录项辅助二进制 SHA-256 `29ef90f7a64dda3d8bfdb873914a8f89b9c8b5acb5c1f829c94f8f766447f35c`（15,744 字节）；ad-hoc 临时签名（无 `TeamIdentifier`），CDHash `8c625b23591bae69b278ef9e472062f63f83cd2f`，Signing identifier `macos-stealer-v2-555549446f56834de0d13da4bdbafa7f51003efb`，Campaign tag `i2`。
  * **C2 与区块链基础设施**：主 C2 `hxxps://flylikeabirdmyhoneypie[.]com/api/sync`；以太坊公共 JSON-RPC 节点 `ethereum-rpc.publicnode[.]com`、`eth.llamarpc[.]com`、`1rpc[.]io/eth`、`eth.drpc[.]org`（EtherHiding 解析）；配置与字符串表涉及多条攻击者加密钱包地址（如 Ethereum `0xd29c255988e44134c4dF81627D03eEf4D7B15E10`、`0xF8220BeCdecB874437830F135769D98628Ff0F78` 及 Bitcoin Cash `bitcoincash:qzjl0rs07skraanpdln8vmva73sdgylz6sq920569m` 等）。
  * **诱导权限**：系统设置「完全磁盘访问（Full Disk Access）」及本地用户登录密码。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：载荷启动、环境检验与配置解密

* **行为序列与强迫交互**：
  1. 恶意 `x86_64` Rust 载荷在 Intel Mac 上运行后，先检查主机时区与系统语言，若命中俄罗斯及独联体（CIS）名单则中止执行。
  2. 通过 8 项反调试、反虚拟机与系统完整性保护（SIP）环境检查累加生成密钥种子，解密内置加密配置并经公共以太坊节点调用智能合约读取 EtherHiding 远控配置。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：反汇编视图展示环境密钥种子累加器及其 8 处检测引用](../../../../assets/report_screenshots/p1_perm/www-iru-com-21abcc5b7d_aed6ac6d.png)

#### 阶段 2：伪造系统弹窗与本地 PAM 口令实时核验

* **行为序列与强迫交互**：
  1. 进程构建携带安全输入框的顶层 `NSAlert` 弹窗，按宿主语言匹配多语种诱饵提示（覆盖英语、法语、意大利语、挪威语、丹麦语、瑞典语、印尼语）索取登录密码。
  2. 捕获输入后动态调用系统 PAM 认证栈在本地验证口令有效性；验证失败则循环重弹，直至确认口令真实可用方随信标外传。
* **真实诱骗原话 / 界面文案**：原文仅披露存在多语种本地化密码弹窗机制（`localized_lure_strings`），未引述逐字提示语。

#### 阶段 3：伪装 Finder 异常诱导直跳完全磁盘访问面板

* **行为序列与强迫交互**：
  1. 针对受 macOS 隐私边界限制的数据，载荷弹出加载正版 `Finder.icns` 图标的伪造提示框，诱导用户点击跳转按钮。
  2. 点击后进程调用 `URLWithString:` 直接打开系统设置「完全磁盘访问」面板，诱使受害者手动拨动授权开关，并向操作者上报授权状态（`fda_status`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 对话框加载正版 `Finder.icns` 图标，声称 Finder 已失去对受保护数据的访问权限，并提供「Open Settings（打开设置）」按钮引导跳转设置面板。

#### 阶段 4：双重驻留、敏感窃密与无权限剪贴板劫持

* **行为序列与强迫交互**：
  1. 无论是否取得完全磁盘访问授权，均采集用户目录下的 Chromium 与 Gecko 系列浏览器凭据；若获得授权，进一步打包窃取 iMessage、WhatsApp 数据库及桌面、文档与下载目录加密回传。
  2. 同步注册新旧两代登录项持久化并支持内存加载远程模块，同时后台持续轮询系统剪贴板，一旦匹配主流加密货币钱包地址即悄然替换为攻击者地址截留转账资金。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **环境密钥绑定与混淆通信**：以反分析检测折叠生成 64 位种子，经 HKDF 与 `XChaCha20-Poly1305` 解密配置；敏感符号与接口名在编译期异或编码并在运行时动态解析，网络层通过公共区块链合约只读调用（EtherHiding）与单字段 JSON 加密 POST 载荷掩盖恶意流量。
* **本地认证闭环与跨代驻留**：动态加载 `/usr/lib/libpam.2.dylib` 完成本地口令验真；结合现代 `SMAppService` 登录项注册与内嵌解密的 `LSSharedFileList` 辅助二进制实现跨版本冗余驻留，使仅排查现代后台任务管理列表的清理措施失效。
* **核心战术归类与防御要点**：整体行为可归类为 **Defense Evasion（防御规避）**、**Credential Access（凭据获取）** 与 **Collection / Impact（数据收集与资产劫持）**；端侧防御应重点监控非信任进程跳转 `Privacy_AllFiles` 设置 URI、非常规调用认证库验证输入口令及高频轮询剪贴板的复合行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [PamStealer comes to Intel Macs: Analyzing the x86_64 build of a Rust macOS stealer - Iru](https://www.iru.com/blog/pamstealer)
